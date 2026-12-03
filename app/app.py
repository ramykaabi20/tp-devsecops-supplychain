import os
from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")

# Secret externalise : injecte par Kubernetes (Secret dechiffre via SOPS/Age)
API_KEY = os.environ.get("PAYMENT_API_KEY", "")


@app.get("/api/health")
def health():
    return jsonify(status="ok", version=os.environ.get("APP_VERSION", "1.0.0"))


@app.get("/api/items")
def items():
    return jsonify(items=[{"id": 1, "name": "SBOM"}, {"id": 2, "name": "Cosign"}, {"id": 3, "name": "Kyverno"}],
                   api_key_configured=bool(API_KEY))


@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)  # nosec B104 - ecoute conteneur
