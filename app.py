from flask import Flask, render_template, request, jsonify
import threading
import socket
import os
from storage import Storage
from p2p import P2P
import config

app = Flask(__name__)
storage = Storage()

# get local IP
hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)

p2p = P2P(storage, local_ip, hostname)
p2p.start()

@app.route("/")
def index():
    return render_template("index.html", user=f"{hostname}@{local_ip}")

@app.route("/messages")
def get_messages():
    return jsonify(storage.get_messages())

@app.route("/send", methods=["POST"])
def send():
    data = request.json
    text = data.get("text", "").strip()
    if text:
        p2p.send_message(text)
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    os.environ['FLASK_RUN_PORT'] = str(config.HTTP_PORT)
    os.environ['FLASK_ENV'] = 'development'
    # tylko localhost!
    app.run(host="127.0.0.1", port=config.HTTP_PORT, threaded=True)