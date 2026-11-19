#!/bin/bash
set -u

echo "=== OÜ VeoTäht Logistika — Operatsioonisüsteemide inventuur ==="
printf "%-24s | %s\n" "KONTEINER" "OPERATSIOONISÜSTEEM"
printf "%-24s-+-%s\n" "------------------------" "----------------------------------------"

for c in veotaht-gateway veotaht-kiosk veotaht-map-api veotaht-tms-ecmr veotaht-postgres-db veotaht-mqtt-broker veotaht-truck-01 veotaht-finance-erp veotaht-office-dhs veotaht-mdm-server veotaht-gitea veotaht-devops; do
    OS_NAME=$(docker exec "$c" sh -c 'grep "^PRETTY_NAME=" /etc/os-release 2>/dev/null | cut -d= -f2 | tr -d "\""' 2>/dev/null || echo "Ei ole käivitatud")
    printf "%-24s | %s\n" "$c" "$OS_NAME"
done
