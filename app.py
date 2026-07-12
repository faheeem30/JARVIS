

from flask import Flask, request, jsonify, send_from_directory
from commands import handle_command

app = Flask(__name__, static_folder="static", static_url_path="")


@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/command", methods=["POST"])
def api_command():
    data = request.get_json(silent=True) or {}
    command = (data.get("command") or "").strip()

    if not command:
        return jsonify({"reply": "I didn't catch a command.", "url": None}), 400

    if command.lower() in ("exit", "quit", "stop", "goodbye"):
        return jsonify({"reply": "Goodbye!", "url": None})

    result = handle_command(command)
    return jsonify(result)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    # debug=True for local dev only; disable in production
    app.run(host="0.0.0.0", port=8000, debug=True)
