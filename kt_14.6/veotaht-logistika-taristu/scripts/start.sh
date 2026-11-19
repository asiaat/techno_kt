#!/bin/bash
set -e

echo "=== Käivitan OÜ VeoTäht Logistika täieliku taristu ==="
docker compose up --build -d

echo "Ootan 6 sekundit teenuste käivitumist..."
sleep 6

docker compose ps
echo ""
echo "Veebiliidesed host-masinast:"
echo "  - TähtKaart API:       http://localhost:8080/"
echo "  - TMS / eCMR tellimused: http://localhost:8080/tms/orders"
echo "  - Kliendikiosk:        http://localhost:8090/"
echo "  - Gitea koodihoidla:   http://localhost:3000/"
echo ""
echo "IT-haldusmasinasse sisenemine:"
echo "  docker exec -it veotaht-devops bash"
