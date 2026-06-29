"""
app.py
Render Web Service entry point. Wraps main.call_api() in a small HTTP API
so this fits Render's free Web Service tier, which expects an HTTP server
listening on $PORT (rather than a continuously-running worker process).
"""

import os
from flask import Flask, request, jsonify

from main import call_api

app = Flask(__name__)


@app.get("/")
def health():
    """Health check endpoint -- Render pings this to confirm the service is up."""
    return jsonify({"status": "ok"})


@app.post("/chat")
def chat():
    """
    POST /chat
    Body: {"prompt": "...", "image_path": "optional/path/on/disk.png"}
    """
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt")
    if not prompt:
        return jsonify({"error": "Missing 'prompt' in request body"}), 400

    image_path = data.get("image_path")
    max_tokens = data.get("max_tokens", 1024)
    try:
        result = call_api(prompt, image_path=image_path, max_tokens=max_tokens)
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

    return jsonify(result)


if __name__ == "__main__":
    # Local dev only -- in the Docker image, gunicorn serves the app instead.
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
