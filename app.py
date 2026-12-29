
from flask import Flask, jsonify, request, render_template
from pathlib import Path
import json
import os
import threading

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# Database storage
DATA_FILE = Path(
    os.environ.get("DATA_FILE", "data/auction_state.json")
)

DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

lock = threading.Lock()


# Read auction data
def read_state():
    if not DATA_FILE.exists():
        return {}

    try:
        return json.loads(
            DATA_FILE.read_text(encoding="utf-8")
        )
    except (OSError, json.JSONDecodeError):
        return {}


# Main application
@app.route("/")
def home():
    return render_template("index.html")


# Health check
@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "BUILT YOUR TEAM backend is running"
    })


# Get auction data
@app.route("/api/state", methods=["GET"])
def get_state():
    with lock:
        return jsonify({
            "state": read_state()
        })


# Save auction data
@app.route("/api/state", methods=["POST"])
def save_state():

    state = request.get_json(silent=True)

    if not isinstance(state, dict):
        return jsonify({
            "status": "error",
            "message": "Invalid auction data"
        }), 400

    try:
        with lock:

            temporary = DATA_FILE.with_suffix(".tmp")

            temporary.write_text(
                json.dumps(state, ensure_ascii=False),
                encoding="utf-8"
            )

            temporary.replace(DATA_FILE)

        return jsonify({
            "status": "success",
            "message": "Auction data saved successfully"
        })

    except OSError as error:

        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500


# Run server
if __name__ == "__main__":

    PORT = int(os.environ.get("PORT", 5000))

    print("------------------------------------")
    print("       BUILT YOUR TEAM")
    print("------------------------------------")
    print("Server starting...")
    print("Computer: http://127.0.0.1:5000")
    print("Phone: http://10.75.226.95:5000")
    print("------------------------------------")

    app.run(
        host="0.0.0.0",
        port=PORT,
        debug=False,
        threaded=True
    )
