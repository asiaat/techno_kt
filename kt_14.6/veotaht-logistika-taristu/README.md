# OÜ VeoTäht Logistika — Mitmekesine Docker-taristu (7 erinevat Linuxi distributsiooni)

See arhiiv sisaldab virtuaalse transpordi- ja logistikaettevõtte **OÜ VeoTäht Logistika** täielikku Docker Compose taristut, kus iga osakonna infosüsteem töötab omaette konteineris ja erineval operatsioonisüsteemil.

## Teenused ja operatsioonisüsteemid

| Teenus | Konteiner | Operatsioonisüsteem | Port (host) | Osakond / Roll |
| :--- | :--- | :--- | :--- | :--- |
| `nginx-gateway` | `veotaht-gateway` | **Alpine Linux 3.20** | `8080` | DMZ veebilüüs (TähtKaart & TMS suunamine) |
| `client-kiosk` | `veotaht-kiosk` | **AlmaLinux 9** | `8090` | Fuajee ja terminali kliendi-/autojuhi piletikiosk |
| `tahtkaart-api` | `veotaht-map-api` | **Debian 12 (Bookworm)** | sisemine `5000` | TähtKaart kaardi- ja telemaatika REST API (Python) |
| `tms-ecmr` | `veotaht-tms-ecmr` | **Debian 12 + Node.js 22** | sisemine `4000` | Tellimuste haldus (TMS) ja e-veoselehed (eCMR) |
| `tahtkaart-db` | `veotaht-postgres-db` | **Alpine Linux** | sisemine `5432` | PostgreSQL andmebaas (sõidukid, tellimused, piletid) |
| `mqtt-broker` | `veotaht-mqtt-broker` | **Alpine Linux** | sisemine `1883` | Sõidukite telemaatika MQTT sõnumivahendaja |
| `veoclient-truck-01` | `veotaht-truck-01` | **Ubuntu 24.04 LTS** | — | Veoki `EE-999-VEO` pardaarvuti simulaator (`VeoClient`) |
| `finance-erp` | `veotaht-finance-erp` | **Rocky Linux 9** | sisemine `8000` | Finantsosakonna ERP ja arveldusserver |
| `office-dhs` | `veotaht-office-dhs` | **openSUSE Leap 15.6** | sisemine `8081` | Kontori ja personali dokumendihaldussüsteem (DHS) |
| `mdm-server` | `veotaht-mdm-server` | **Fedora 41** | sisemine `8082` | Tahvelarvutite ja tööjaamade MDM + OTA-server |
| `git-server` | `veotaht-gitea` | **Alpine Linux (Rootless)** | `3000` | IT- ja arendusosakonna Git-koodihoidla (Gitea) |
| `devops-workstation` | `veotaht-devops` | **Debian 12** | — | IT-halduri tööjaam (ligipääs kõigisse võrkudesse) |

## Kiirkäivitamine

```bash
chmod +x scripts/*.sh
./scripts/start.sh
```

Avatavad veebiliidesed brauseris:
- **TähtKaart API (läbi DMZ lüüsi):** http://localhost:8080/
- **TMS / eCMR veoselehed (läbi DMZ lüüsi):** http://localhost:8080/tms/orders
- **Kliendi- ja autojuhtide piletikiosk:** http://localhost:8090/
- **IT-osakonna Git-server (Gitea):** http://localhost:3000/

## Skriptid
- `./scripts/start.sh` — ehitab ja käivitab kogu ettevõtte taristu.
- `./scripts/status.sh` — kontrollib kõiki teenuseid, API-sid, kioski, ERP-d, DHS-i ja MDM-i.
- `./scripts/os-inventory.sh` — küsib igast konteinerist tema operatsioonisüsteemi (`/etc/os-release`) ja kuvab koondtabeli.
- `./scripts/stop.sh` — peatab ja puhastab kogu keskkonna.
