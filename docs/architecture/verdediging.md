# Voorbereiding mondelinge verdediging

## Verloop (ongeveer 20 minuten)

1. Architectuur, max. 4 min: zie overview.md.
2. Live demo, max. 8 min.
3. Negatieve test, max. 5 min (de docent kiest).
4. Individuele vragen.

## Demo

Tailscale-profiel 2270 volstaat voor alles (tailscale switch 2270).

| Tijd | Onderdeel | Wat je toont | Wat je zegt |
|---|---|---|---|
| 0-3 | Enrollment | uitnodiging, registratie, pending, goedkeuren | registreren geeft geen rechten |
| 3-5 | Jellyfin | http://jellyfin.pixelpeak.test/sso/OID/start/authentik, testvideo | OIDC, alleen pp-media-users, direct play |
| 5-6.30 | Wereldkaart | pp-test-map mag, pp-test-playtester niet | forward auth op groep |
| 6.30-8 | Minecraft | game.pixelpeak.test, client 26.1.2 | Tailscale-groep en whitelist |

## Negatieve tests

| Test | Wat je doet | Verwacht | Waarom |
|---|---|---|---|
| MAP-02 | als pp-test-playtester naar http://map.pixelpeak.test | geweigerd | ingelogd is nog niet bevoegd |
| IAM-02 | curl.exe -sI -H "X-authentik-username: akadmin" http://admin.pixelpeak.test/ | 302 | Traefik vraagt Authentik en vertrouwt de client niet |
| MAP-03 | curl.exe --max-time 3 http://10.20.27.173:8082/ (labtunnel aan) | timeout | alleen edge01 mag erbij |
| VPN-03 | tailscale switch 3eeb, Test-NetConnection game.pixelpeak.test -Port 25565, daarna terug naar 2270 | False | de Tailscale-policy laat dit niet toe |

## Onverwachte fout onderzoeken

In deze volgorde: DNS, netwerk en poort, Traefik, Authentik, applicatie. Per stap: hypothese, controle, oorzaak, oplossing.

## Netwerktoegang tegenover authenticatie

Tailscale en firewallregels bepalen wat je kunt bereiken. Authentik bepaalt wie je bent en in welke groep je zit. De applicatie of de proxy dwingt af wat je mag.

## Restrisico's

1. Geen back-up: dataverlies is blijvend. Voorstel: back-up buiten de host met geteste restore.
2. Uitval van Authentik: geen nieuwe SSO-login. Voorstel: redundante IdP en database.
3. Een lopende Jellyfin-sessie overleeft deactivatie: bij offboarding ook in Jellyfin ingrijpen.
4. De Proxmox-host is voor een gast bereikbaar (SEC-01). Voorstel: firewall op de host, in overleg met de docent.

## Component toelichten: forward auth

Client, Traefik, controle bij de outpost van Authentik, login en groepscontrole, pas daarna de backend (overview.md, 3.3).
