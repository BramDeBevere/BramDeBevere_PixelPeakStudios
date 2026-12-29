# Monitoring (bonus)

## Waarschuwingen bij hoog CPU-, RAM- of diskgebruik (bonus, stap 034.3)

### Wat

check_resources.py draait op edge01, media01 en game01 via een systemd-timer (elke 5 minuten).
Het meet de load van 5 minuten per vCPU, het gebruikte RAM en de rootschijf. Vanaf 85% komt
er een regel WAARSCHUWING in journald (prioriteit warning) en mislukt de service (exitcode 1).

Bekijken op een VM:

    sudo journalctl -t pp-resources -p warning

### Installatie (per VM)

Bestanden kopieren met scp, daarna op de VM:

    sudo install -m 755 check_resources.py /usr/local/bin/pp-check-resources.py
    sudo install -m 644 pp-resources.service pp-resources.timer /etc/systemd/system/
    sudo systemctl daemon-reload
    sudo systemctl enable --now pp-resources.timer

### Beveiliging

De service draait met een tijdelijke gebruiker zonder rechten (DynamicUser), kan niets aan
het systeem wijzigen (ProtectSystem=strict, NoNewPrivileges), opent geen poort en verstuurt niets.

### Test (2026-12-28)

- edge01: CPU=0% RAM=26% DISK=26%; met WARN_RAM=1 kwam er WAARSCHUWING RAM en exitcode 1.
- media01: CPU=15% RAM=38% DISK=24%, timer gepland.
- game01: CPU=2% RAM=60% DISK=29%, timer gepland.

### Beperkingen

Er wordt niemand automatisch verwittigd: de beheerder moet het log of systemctl --failed
bekijken. De waarschuwing is enkel op edge01 nagebootst. Het gedrag na een herstart is niet getest.

## Statuspagina (bonus, stap 034.6)

### Wat

generate_status.py draait elke minuut op edge01 (pp-status.timer) en schrijft
/srv/pp-status/index.html. De container pp-status (nginx) toont die via Traefik op
http://status.pixelpeak.test. Alle instellingen staan in bestanden.

### Beveiliging

- Enkel dienstnaam, OK of STORING en het tijdstip: geen adressen, versies of foutmeldingen.
- IP-filter in Traefik: enkel de beheerpc (labadres en Tailscale-adres).
- De container publiceert geen poort en leest de map read-only. Het script draait als nobody.

### Test (2026-12-28)

- Meting op edge01: alle zes diensten OK.
- Beheerpc: 200 OK met de tabel.
- media01: 403.
- CI: de run op commit 38977bc is geslaagd.

### Beperkingen

Het verkeer loopt over HTTP. Een echte storing is niet op het lab nagebootst.
Krijgt de beheerpc een ander adres, dan moet het IP-filter in dynamic.yml mee veranderen.

### Installatie van de statuspagina (edge01)

Kopieer eerst met scp naar edge01: generate_status.py, pp-status.service, pp-status.timer,
edge01/compose.yml (als status-compose.yml) en edge01/traefik/dynamic.yml (als status-dynamic.yml).
Daarna op edge01:

    sudo install -d -o nobody -g nogroup -m 755 /srv/pp-status
    sudo install -m 755 generate_status.py /usr/local/bin/pp-generate-status.py
    sudo install -m 644 pp-status.service pp-status.timer /etc/systemd/system/
    sudo systemctl daemon-reload
    sudo systemctl enable --now pp-status.timer
    cp status-compose.yml traefik/compose.yml
    cd traefik
    sudo docker compose up -d
    sudo cp ~/status-dynamic.yml /etc/traefik/dynamic/dynamic.yml

Terugdraaien: de vorige versies staan in ~/compose.yml.voor-status en ~/dynamic.yml.voor-status.
