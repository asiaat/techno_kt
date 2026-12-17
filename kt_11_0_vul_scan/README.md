# IT süsteemide haavatavused ja teenuste skaneerimise labor (Docker)

See labor on ette nähtud tehnoloogiakolledži küberturvalisuse ja võrgunduse üliõpilastele. Labori käigus õpitakse tundma sisevõrgu luuret (Recon), teenuste versioonide tuvastamist Nmapi abil ning auditeerima ja paigatma PHP rakenduste Command Injection (*php2shell*) haavatavusi.

---

## 🚀 Kiirstart

1. Paki arhiiv lahti oma töökataloogi:
   ```bash
   unzip kt_11_0_vuln_scan.zip
   cd kt_11_0_vuln_scan
   ```
2. Käivita labor:
   ```bash
   docker compose up -d
   docker compose ps
   ```

---

## 📋 Labori käigud ja ülesanded

### Samm 1: Võrgu inventuur (Host Discovery)
Otsi üles kõik aktiivsed hostid alamvõrgus:
```bash
docker compose exec scanner nmap -sn 172.30.0.0/24
```

### Samm 2: Teenuste versioonide tuvastamine
Skaneeri sihtmärke versioonide tuvastamiseks (`-sV`):
```bash
docker compose exec scanner nmap -sV 172.30.0.10 172.30.0.12 172.30.0.11
```

### Samm 3: Haavatavuste skriptide (NSE) käivitamine
```bash
docker compose exec scanner nmap -sV --script vuln,http-headers 172.30.0.10 172.30.0.12
```

### Samm 4: PHP *php2shell* auditeerimine ja turvamine
1. **Testi HTTP päiseid ja haavatavust:**
   ```bash
   docker compose exec scanner bash -c "curl -I http://172.30.0.12/status.php"
   docker compose exec scanner bash -c "curl -s 'http://172.30.0.12/status.php?host=127.0.0.1'"
   ```
2. **Rakenda turvameetmed (`security.ini`):**
   Loo PHP konteinerisse turvakonfiguratsioon, mis blokeerib ohtlikud funktsioonid ja peidab PHP versiooni:
   ```bash
   docker compose exec -T php_target sh -c 'printf "expose_php = Off\ndisable_functions = exec,passthru,shell_exec,system,proc_open,popen\nallow_url_fopen = Off\nallow_url_include = Off\n" > /usr/local/etc/php/conf.d/zz-security.ini'
   ```

Kontrolli kas fail tekkis:
```bash
   docker compose exec php_target cat /usr/local/etc/php/conf.d/zz-security.ini
   ```

   
3. **Taaskäivita PHP konteiner:**
   ```bash
   docker compose restart php_target
   ```
4. **Verifitseeri parandust:** Testi `curl` käsuga uuesti ja veendu, et käsk on blokeeritud ja versiooniinfo peidetud.

### Samm 5: Süsteemi paikamine (Remediation)
1. Uuenda `docker-compose.yml` failis `web_target` pilt uuemale versioonile: `image: httpd:2.4.62`
2. Rakenda muudatused:
   ```bash
   docker compose up -d
   ```
3. Kontrolli uuesti Nmapiga, et vananenud Apache versioon on asendatud.

---

## 🧹 Labori puhastus
Kui labor on läbitud, sulge keskkond ja kustuta võrgud:
```bash
docker compose down -v
```
