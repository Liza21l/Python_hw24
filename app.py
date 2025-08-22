# Task1

from flask import Flask, jsonify, request
import logging
import pytest

app = Flask(__name__)
# logging.basicConfig(level=logging.INFO)

# @app.route('/error', methods=['GET'])
# def error():
#     app.logger.error("An error occurred while accessing /error route")
#     return jsonify({"error": "Something went wrong"}), 500

#    Task 2

# @app.route('/user', methods=['POST'])
# def user():
#     data = request.get_json()

#     if not data or "username" not in data:
#         app.logger.warning("Missing 'username' in request data")
#         return jsonify({"error": "Username is required"}), 400

#     username = data["username"]

#     app.logger.info(f"Received username '{username}'")
#     return jsonify({"message": f"Hello, {username}!"}), 200

#     Task 3

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if data.get("username") == "admin" and data.get("password") == "secret":
        return jsonify({"message": "Login successful"}), 200
    return jsonify({"message": "Invalid credentials"}), 401

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_login(client):
    response = client.post('/login', json={
            "username": "admin",
            "password": "password"
        })
    assert response.status_code == 401
    assert response.get_json() == {"message": "Invalid credentials"}

def test_login_invalid_credentials(client):
    response = client.post('/login', json={
        "username": "wrong_user",
        "password": "wrong_pass"
    })
    assert response.status_code == 401
    assert response.get_json() == {"message": "Invalid credentials"}


if __name__ == '__main__':
    app.run(debug=True)


