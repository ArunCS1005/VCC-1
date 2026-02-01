from flask import Flask, jsonify
import requests

app = Flask(__name__)

SERVICE_URL = "http://<VM-2-IP>:5001"

@app.route("/")
def api_gateway():
    response = requests.get(SERVICE_URL).json()

    final_response = {
        "api": "API Gateway (VM-1)",
        "status": "Success",
        "path": "Client → API VM → Service VM → API VM → Client",
        "received_message": response["message"],
        "timestamp_from_service": response["timestamp"]
    }

    return jsonify(final_response)

app.run(host="0.0.0.0", port=5000)
