# Waarschuwingen bij hoog CPU-, RAM- of diskgebruik (bonus, stap 034.3)

## Wat

check_resources.py draait op edge01, media01 en game01 via een systemd-timer (elke 5 minuten).
Het meet de load van 5 minuten per vCPU, het gebruikte RAM en de rootschijf. Vanaf 85% komt
er een regel WAARSCHUWING in journald (prioriteit warning) en mislukt de service (exitcode 1).

Bekijken op een VM:

    sudo journalctl -t pp-resources -p warning

## Installatie (per VM)

Bestanden kopieren met scp, daarna op de VM:

    sudo install -m 755 check_resources.py /usr/local/bin/pp-check-resources.py
    sudo install -m 644 pp-resources.service pp-resources.timer /etc/systemd/system/
    sudo systemctl daemon-reload
    sudo systemctl enable --now pp-resources.timer

## Beveiliging

De service draait met een tijdelijke gebruiker zonder rechten (DynamicUser), kan niets aan
het systeem wijzigen (ProtectSystem=strict, NoNewPrivileges), opent geen poort en verstuurt niets.

## Test (2026-12-28)

- edge01: CPU=0% RAM=26% DISK=26%; met WARN_RAM=1 kwam er WAARSCHUWING RAM en exitcode 1.
- media01: CPU=15% RAM=38% DISK=24%, timer gepland.
- game01: CPU=2% RAM=60% DISK=29%, timer gepland.

## Beperkingen

Er wordt niemand automatisch verwittigd: de beheerder moet het log of systemctl --failed
bekijken. De waarschuwing is enkel op edge01 nagebootst. Het gedrag na een herstart is niet getest.
