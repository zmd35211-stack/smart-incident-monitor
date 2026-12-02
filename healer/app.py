
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/alerts", methods=["POST"])
def receive_alert():
    alert_data = request.json
    print("Received alert payload:", alert_data, flush=True)

    for alert in alert_data.get("alerts", []):
        if (
            alert.get("status") == "firing"
            and alert.get("labels", {}).get("alertname")
            == "SmartIncidentAppUnhealthy"
        ):
            print("🚨 Application unhealthy!")
            print("Starting automatic recovery...")

            response = requests.get(
                "http://app:5000/failure/off",
                timeout=10
            )

            print("Recovery response:", response.text)

    return jsonify({"message": "Alert received"}), 200


@app.route("/health")
def health():
    return jsonify({"status": "healer running"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
