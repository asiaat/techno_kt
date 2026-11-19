#!/bin/bash
set -u

echo "=== 1. Konteinerite olek ==="
docker compose ps

echo ""
echo "=== 2. TähtKaart API (http://localhost:8080/) ==="
curl -s http://localhost:8080/
echo ""

echo ""
echo "=== 3. TMS / eCMR (http://localhost:8080/tms/orders) ==="
curl -s http://localhost:8080/tms/orders
echo ""

echo ""
echo "=== 4. Kliendikiosk (http://localhost:8090/api/tickets) ==="
curl -s http://localhost:8090/api/tickets
echo ""

echo ""
echo "=== 5. Sisevõrgu teenuste kontroll IT-haldusmasinast ==="
echo "--- Finants ERP (Rocky Linux 9) ---"
docker exec veotaht-devops curl -s http://finance-erp:8000/arved.csv
echo "--- Kontori DHS (openSUSE Leap 15.6) ---"
docker exec veotaht-devops curl -s http://office-dhs:8081/lepingute_register.csv
echo "--- MDM Server (Fedora 41) ---"
docker exec veotaht-devops curl -s http://mdm-server:8082/devices.json
echo ""
