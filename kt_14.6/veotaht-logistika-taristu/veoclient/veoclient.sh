#!/bin/bash
set -u

TRUCK_ID="${TRUCK_ID:-EE-999-VEO}"
DRIVER_NAME="${DRIVER_NAME:-Jaanus Rebane}"
API_URL="${API_URL:-http://tahtkaart-api:5000/telemetry}"
MQTT_HOST="${MQTT_HOST:-mqtt-broker}"

echo "[VeoClient] Käivitatud sõidukile ${TRUCK_ID} (${DRIVER_NAME}) — Ubuntu 24.04"

while true; do
    LAT="59.43$(shuf -i 10-99 -n 1)"
    LON="24.75$(shuf -i 10-99 -n 1)"
    SPEED="$(shuf -i 65-89 -n 1)"
    FUEL="$(shuf -i 40-95 -n 1)"
    TEMP="-18.$((RANDOM % 9))"

    PAYLOAD=$(printf '{"truck_id":"%s","driver":"%s","lat":%s,"lon":%s,"speed_kmh":%s,"fuel_pct":%s,"cargo_temp_c":%s}' \
        "$TRUCK_ID" "$DRIVER_NAME" "$LAT" "$LON" "$SPEED" "$FUEL" "$TEMP")

    curl -s -m 3 -X POST -H "Content-Type: application/json" -d "${PAYLOAD}" "${API_URL}" > /dev/null || true
    mosquitto_pub -h "${MQTT_HOST}" -t "fleet/${TRUCK_ID}/telemetry" -m "${PAYLOAD}" 2>/dev/null || true

    echo "[VeoClient] Saadetud: ${PAYLOAD}"
    sleep 10
done
