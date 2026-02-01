from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def send_message():
    message = {
        "service": "Message Service (VM-2)",
        "message": "Hello from VM-2! This message travelled across VMs.",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return jsonify(message)

app.run(host="0.0.0.0", port=5001)
