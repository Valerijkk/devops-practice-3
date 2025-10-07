from flask import Flask, request, jsonify
from collections import deque
import time

app = Flask(__name__)
EVENTS = deque(maxlen=1000)

@app.route("/api/health")
def health():
    return {"status": "ok"}

@app.route("/api/collect", methods=["POST"])
def collect():
    data = request.get_json(force=True, silent=True) or {}
    data["_ts"] = time.time()
    EVENTS.appendleft(data)
    return {"saved": True, "size": len(EVENTS)}

@app.route("/api/events")
def events():
    return jsonify(list(EVENTS)[:50])

@app.route("/")
def root():
    return "main-app: see /api/health, /api/events\n"

if __name__ == "__main__":
    # ВАЖНО: запуск веб-сервера внутри контейнера
    app.run(host="0.0.0.0", port=5000)
