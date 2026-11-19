from flask import Flask, request, jsonify
from datetime import datetime, timezone

app = Flask(__name__)
fleet_state = {}


@app.route("/")
def index():
    return jsonify({
        "organization": "OÜ VeoTäht Logistika",
        "service": "TähtKaart Kaardi- ja Telemaatika API",
        "owner": "Tõnis Mets (Logistikajuht) / Laura Kivi (Tech Lead)",
        "os": "Debian 12 (Bookworm)",
        "active_trucks": len(fleet_state),
        "fleet": fleet_state
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/telemetry", methods=["POST"])
def telemetry():
    data = request.get_json(force=True)
    truck_id = data.get("truck_id", "unknown")
    data["received_at"] = datetime.now(timezone.utc).isoformat()
    fleet_state[truck_id] = data
    return jsonify({"status": "received", "truck_id": truck_id}), 200


@app.route("/fleet/<truck_id>", methods=["GET"])
def get_truck(truck_id):
    if truck_id not in fleet_state:
        return jsonify({"error": "Sõidukit ei leitud"}), 404
    return jsonify(fleet_state[truck_id]), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
