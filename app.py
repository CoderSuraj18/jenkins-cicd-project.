from flask import Flask, jsonify
import os

app = Flask(__name__)

APP_NAME = "DevOps CI/CD Demo"
APP_VERSION = "1.0.0"
APP_ENV = os.getenv("APP_ENV", "development")


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to DevOps CI/CD Project!",
        "application": APP_NAME,
        "version": APP_VERSION
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/info")
def info():
    return jsonify({
        "application": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
