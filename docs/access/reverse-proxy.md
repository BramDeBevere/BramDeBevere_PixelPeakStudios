# Reverse proxy (Traefik op edge01)

Dit document beschrijft hoe webverkeer naar de backends loopt, welke routes er zijn, hoe de configuratie
is opgebouwd en welke ontwerpkeuzes erachter zitten. Het volgt eis 6.5 van de opdracht.

Gecontroleerd met de live configuratie op edge01 (10.20.27.171) (dynamic.yml en compose.yml; de live compose-map is /home/bram/traefik).

## 1. Rol van Traefik

- Traefik draait op `edge01` (10.20.27.171) als Docker-container via Compose (`edge01/compose.yml`),
  image `traefik:v3.2` (vastgepind, geen `latest`).
- Traefik is het enige normale toegangspunt voor de webdiensten. De backends draaien op andere VM's
  (`media01`, `game01`); de container op edge01 deelt dus geen Docker-host met die backends.
- Minecraft (25565) loopt niet via Traefik, dat is geen HTTP (zie `docs/access/tailscale-policy.md`).
- Traefik beslist enkel *waarheen* een request gaat (host-based routing). Wie een dienst *mag gebruiken*
  beslist Authentik, niet Traefik (zie ontwerpkeuze #17 hieronder).

## 2. Static versus dynamic configuratie

| | Static config | Dynamic config |
|---|---|---|
| Bestand in de repo | `edge01/traefik/traefik.yml` | `edge01/traefik/dynamic.yml` |
| Pad op edge01 | `/etc/traefik/traefik.yml` | `/etc/traefik/dynamic/dynamic.yml` |
| Inhoud | entrypoints, provider, API/dashboard, log, accesslog | routers en services per dienst |
| Wijziging | vereist een herstart van de container | wordt automatisch ingelezen (`watch: true`) |

Beide worden read-only in de container gemount (`edge01/compose.yml`): het bestand `traefik.yml` en de map
`/etc/traefik/dynamic`. Wie een route toevoegt, wijzigt alleen de dynamic config.

Static config in het kort:
- Entrypoints `web` (`:80`) en `websecure` (`:443`).
- Provider: enkel `file`, map `/etc/traefik/dynamic`, `watch: true`. De Docker-provider is uitgeschakeld (#18).
- `api.dashboard: false` en `api.insecure: false`: het dashboard is niet bereikbaar. Op de host zijn enkel
  poort 80 en 443 gepubliceerd (gecontroleerd met `docker ps` op 2026-12-07), poort 8080 niet.
- `log.level: INFO`.
- Accesslog naar `/var/log/traefik/access.log` (volume `traefik-logs`), met `headers.defaultMode: drop`:
  request-headers worden niet bewaard, zodat geen tokens of cookies in de logs terechtkomen.

## 3. Routes

### Actief (`join` tot `admin` bevestigd op 2026-12-10, `status` getest op 2026-12-28)

| Router | Regel | Entrypoint | Service (backend) | Beveiliging | Test |
|---|---|---|---|---|---|
| `join` | `Host(join.pixelpeak.test)` | `web` | `join-svc` -> `http://10.20.27.172:8081` (media01) | geen login (publieke uitnodigingspagina) | WEB-01, WEB-02 |
| `map` | `Host(map.pixelpeak.test)` | `web` | `map-svc` -> `http://10.20.27.173:8082` (game01) | forward auth (`admin-auth`), groep `pp-map-viewers`; router `map-outpost` voor `/outpost.goauthentik.io/` | MAP-01/MAP-02/MAP-03 |
| `auth` | `Host(auth.pixelpeak.test)` | `web` | `auth-svc` -> `http://10.20.27.172:9000` (media01) | geen forward auth (dit is de Authentik-loginpagina zelf); backendpoort 9000 enkel bereikbaar vanaf edge01 (DOCKER-USER) | PRX-01 |
| `auth-secure` | `Host(auth.pixelpeak.test)` | `websecure` (TLS, certificaat van de PixelPeak Lab CA) | `auth-svc` -> `http://10.20.27.172:9000` (media01) | TLS-terminatie op Traefik, geen forward auth (de loginpagina zelf); nodig omdat de Jellyfin SSO-plugin een http-endpoint weigert (decisions-log #44) | JEL-01, runbook sectie 28 |
| `jellyfin` | `Host(jellyfin.pixelpeak.test)` | `web` | `jellyfin-svc` -> `http://10.20.27.172:8096` (media01) | geen Traefik-login; Jellyfin-login via Authentik OIDC (plugin) en alleen `pp-media-users`; backendpoort 8096 afgeschermd met DOCKER-USER, enkel edge01 (023.6, PRX-02, runbook sectie 32) | JEL-01, JEL-02 |
| `admin` en `admin-outpost` | `Host(admin.pixelpeak.test)` (outpostpad /outpost.goauthentik.io/, priority 100) | `web` | `admin-svc` -> `http://10.20.27.172:8083` (media01) | Authentik forward auth via middleware `admin-auth` naar de outpost op 10.20.27.172:9000; groep pp-it-admins; TOTP als step-up MFA (024.3); zelf aangeleverde identity-headers omzeilen de login niet (024.4) | IAM-01, IAM-02 |
| `status` | `Host(status.pixelpeak.test)` | `web` | `status-svc` -> `http://pp-status:80` (edge01) | IP-filter `status-allow`: enkel de beheerpc | `monitoring/README.md` |

De backendpoort 8081 op media01 is enkel bereikbaar vanaf edge01 (DOCKER-USER-regels, recept in
`docs/operations/installation-runbook.md` sectie 12, oorzaak en fix in decisions-log #19 en #20).
De backendpoort 8082 op game01 (wereldkaart) is gebonden op het labadres van game01 en sinds 2026-12-08 enkel bereikbaar vanaf edge01 (zelfde DOCKER-USER-techniek, runbook sectie 15, decisions-log #29).
Andere bronnen krijgen een timeout, de route via Traefik (`map.pixelpeak.test`) blijft werken.

Dit overzicht moet bij elke nieuwe route in dezelfde stap worden bijgewerkt.

## 4. Ontwerpkeuzes

- **#17: entrypoints op alle interfaces (`:80`/`:443`), geen aparte "lokaal"- en "tailscale"-entrypoint.**
  edge01 heeft twee adressen (labadres 10.20.27.171 en Tailscale-adres 100.123.3.121). Eén entrypoint op
  alle interfaces bedient beide met identieke routes, zoals eis 6.5 vraagt. Het onderscheid tussen
  "kan verbinden" en "mag gebruiken" ligt bij Authentik, niet bij een gesplitste Traefik.
- **#18: enkel de file-provider, Docker-provider uit.** De Docker-provider gaf een blijvende API-versiefout
  (client 1.24, minimum 1.40) in Traefik v3.2. Ze is ook niet nodig, want alle backends staan extern op
  media01/game01.
- **Backends bereikbaar voor Traefik, niet voor gebruikers:** backendpoorten worden op de backend-VM
  afgeschermd met `DOCKER-USER`-regels, zodat alleen edge01 erdoor mag (WEB-02, #19, #20).
- **Static en dynamic bewust gescheiden** (eis 6.5): routes aanpassen kan zonder herstart.

## 5. Bewijs

| Test | Resultaat | Datum | Waar gedocumenteerd |
|---|---|---|---|
| WEB-01 (`join.pixelpeak.test` via DNS + Traefik, vanaf bramlaptop) | 200 OK | 2026-12-06 | `docs/operations/installation-runbook.md` sectie 12 |
| WEB-02 (backend 8081 enkel vanaf edge01) | edge01: 200 OK, pc: timeout | 2026-12-06 | idem, en decisions-log #20 |
| Live config = repo-config | identiek | 2026-12-07 | dit document |
| `auth.pixelpeak.test` via DNS + Traefik, vanaf bramlaptop | 302 naar de Authentik-loginflow | 2026-12-10 | `docs/operations/installation-runbook.md` sectie 27 |
| Backend 9000 enkel vanaf edge01 | edge01: 302, pc: timeout (exitcode 28) | 2026-12-10 | idem |
| `https://auth.pixelpeak.test/` op edge01 met `--cacert` van de eigen CA | HTTP/2 302 | 2026-12-10 | `docs/operations/installation-runbook.md` sectie 28 |
| Host-header `jellyfin.pixelpeak.test` op Traefik, met join, map en auth als regressie | 302, 200, 200, 302 | 2026-12-10 | idem |

## 6. Nog niet gedaan (eerlijk overzicht)

- **TLS enkel voor `auth.pixelpeak.test` (sinds 023.2):** `websecure` (443) heeft nu een router en een certificaat (interne CA, tot 2027-12-10). Alle andere routes lopen nog
  over HTTP op `web`. TLS is bonus (sectie 13 van de opdracht).
- **Geen centrale security headers:** eis 6.5 vraagt dit "waar ze de applicatie niet breken". Nog niet
  geconfigureerd.
- **Geen aparte WebSocket-/forwarded-headerconfiguratie voor Jellyfin:** de route staat er (023.2), login en afspelen werken zonder; WebSocket-functies zijn niet apart getest.
- **Lab-pad (10.20.27.171) alleen vanaf edge01 zelf getest;** het tailnetpad is ook vanaf bramlaptop getest.

## Security headers en accesslog

De middleware `sec-headers` (in `dynamic.yml`) hangt in `traefik.yml` aan beide entrypoints en geldt dus voor alle routes:

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: SAMEORIGIN`
- `Referrer-Policy: same-origin`

In de accesslog worden `RequestPath` en `RequestLine` weggelaten, zodat er geen URL's met tokens bewaard worden. Regels van voor deze wijziging bevatten nog wel URL's.

Getest op edge01 op 2026-12-31: `join` geeft 200 met de drie headers, `jellyfin` geeft 302 en de nieuwe logregels tonen `-` in plaats van de URL.
