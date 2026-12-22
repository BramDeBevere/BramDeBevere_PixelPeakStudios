# Risicoregister (stap 029)

## Inventaris (029.1)

| ID | Risico | Bron |
|---|---|---|
| R-01 | Solo-uitvoering en onbeantwoorde docentvragen (scope, deadline, pluginversie, Guest-client) | STATUS.md, stap 001.2 |
| R-02 | Authentik en PostgreSQL op media01 zijn een single point of failure voor de SSO-login van Jellyfin, de kaart en de adminapp | stap 026 |
| R-03 | edge01 is een single point of failure voor Traefik, interne DNS en Tailscale-toegang tot de webdiensten | ip-plan, decisions-log #16 en #17 |
| R-04 | Alle VM's draaien op een Proxmox-host, zonder hoge beschikbaarheid | resource-budget.md |
| R-05 | Geen back-upprocedure ingericht voor de Minecraft-wereld; voor de Authentik-database en Jellyfin-configuratie is er geen beschreven | game01/README.md |
| R-06 | Geen TLS op de webroutes behalve auth.pixelpeak.test: verkeer en sessiecookies zijn onversleuteld op het labpad | decisions-log #44 |
| R-07 | Eigen interne CA: de pc vertrouwt ze niet, certificaat en CA verlopen op 2027-12-10, CA-sleutel enkel op edge01 | STATUS.md punt 8 |
| R-08 | Na deactivatie in Authentik blijft een lopende Jellyfin-sessie werken | T-05, enrollment-lifecycle.md |
| R-09 | SEC-01 is BLOCKED: SSH is via het labpad op netwerkniveau bereikbaar | T-01 |
| R-10 | Minecraft-poort 25565 is via het labpad bereikbaar zonder Tailscale | decisions-log #22 en #26 |
| R-11 | Break-glass is een lokaal Jellyfin-beheerdersaccount buiten de centrale identiteit, zonder MFA via Authentik | decisions-log #45 |
| R-12 | Beperkte herleidbaarheid: Jellyfin logt het adres van edge01, een weigering of sessieverwijdering heeft geen eigen auditevent | STATUS.md punt 11, stap 021.3 en 023.3 |
| R-13 | Jellyfin SSO-plugin van een derde partij op vastgepinde versies, niet door de docent bevestigd, met niet onderzochte meldingen | decisions-log #43, STATUS.md punt 7 en 10 |
| R-14 | Vastgepinde images en plugin krijgen geen automatische beveiligingsupdates | decisions-log #21, #30, #40 |
| R-15 | Secrets (.env-bestanden, wachtwoorden, TOTP-seed) staan enkel lokaal of bij de student: bij verlies is herstel moeilijk | runbook, break-glass.md |
| R-16 | authentik_host van de outpost is via een directe SQL-update gezet en zo niet reproduceerbaar uit de configuratie | decisions-log #46 |
| R-17 | dnsmasq-lab en dnsmasq-ts botsen op hetzelfde pidbestand bij gelijktijdige herstart | STATUS.md punt 1 |
| R-18 | Niet alle paden zijn getest, onder meer het Tailscale-pad naar admin.pixelpeak.test | STATUS.md |