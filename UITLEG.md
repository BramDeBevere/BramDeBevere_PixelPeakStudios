# UITLEG: alles over PixelPeak Studios

Lees je dit van begin tot einde, dan ken je het project. Details en bewijs staan in [`docs/`](docs/README.md). Stand: 29 december 2026.

## Inhoud

1. [Het project in het kort](#1-het-project-in-het-kort)
2. [Begrippen](#2-begrippen)
3. [Infrastructuur](#3-infrastructuur)
4. [Netwerk, DNS en Tailscale](#4-netwerk-dns-en-tailscale)
5. [De diensten en hun verkeersketen](#5-de-diensten-en-hun-verkeersketen)
6. [Beveiligingslagen](#6-beveiligingslagen)
7. [Identiteit: Authentik](#7-identiteit-authentik)
8. [Wat staat waar](#8-wat-staat-waar)
9. [Wat niet in Git staat](#9-wat-niet-in-git-staat)
10. [Opnieuw opbouwen](#10-opnieuw-opbouwen)
11. [Dagelijks beheer](#11-dagelijks-beheer)
12. [Problemen oplossen](#12-problemen-oplossen)
13. [Testen en CI](#13-testen-en-ci)
14. [Zwakke punten en open werk](#14-zwakke-punten-en-open-werk)
15. [Verdediging](#15-verdediging)

---

## 1. Het project in het kort

Integratieopdracht Ch11 (Enterprise Networking), solo gebouwd door Bram De Bevere. Het scenario: een game- en mediastudio die haar diensten veilig aanbiedt. Er zijn vijf toegangspatronen:

| Nr | Dienst | Voor wie | Hoe beveiligd |
|---|---|---|---|
| 3.1 | Jellyfin (video's) | mediagebruikers | login via Authentik (OIDC) |
| 3.2 | Minecraft | spelers | Tailscale-groep en whitelist |
| 3.3 | Adminapp | IT-beheerders | forward auth, groep en TOTP |
| 3.4 | Uitnodigingspagina | iedereen | publiek, backend afgeschermd |
| 3.5 | Wereldkaart | kaartkijkers | forward auth en groep |

De kern van het hele project: **kunnen verbinden is niet hetzelfde als mogen gebruiken.**

## 2. Begrippen

| Begrip | Betekenis |
|---|---|
| Proxmox | De server waarop de virtuele machines (VM's) draaien |
| Docker / Compose | Diensten in containers; `compose.yml` beschrijft welke |
| Traefik | Reverse proxy: ontvangt webverzoeken en stuurt ze door naar de juiste dienst |
| Authentik | Identity provider: beheert accounts, groepen en logins |
| OIDC | Standaard waarmee een app (Jellyfin) de login aan Authentik overlaat |
| Forward auth | Traefik vraagt eerst aan Authentik of een verzoek door mag |
| Outpost | Het deel van Authentik dat die vraag beantwoordt |
| TOTP | Zescijferige code uit een app, als tweede factor (MFA) |
| Tailscale | VPN; een "tailnet" is je eigen privénetwerk |
| Split DNS | Dezelfde naam krijgt een ander IP-adres naargelang waar je zit |
| DOCKER-USER | Firewallketen waarin je verkeer naar containers filtert |

## 3. Infrastructuur

### Proxmox

- Node `EnterpriseNetworking`, beheer op `https://10.20.27.8:8006`. Door de docent ingesteld: **niet wijzigen**.
- Maximum voor de groep: 5 vCPU, 15 GB RAM, 75 GB opslag.

### De drie VM's (Debian 13, gebruiker `bram`)

| VM | ID | vCPU | RAM | Disk | Lab-IP | Tailscale-IP |
|---|---|---|---|---|---|---|
| `edge01` | 100 | 1 | 1536 MB | 10 GB | 10.20.27.171 | 100.123.3.121 |
| `media01` | 101 | 2 | 5632 MB | 28 GB | 10.20.27.172 | 100.95.153.67 |
| `game01` | 102 | 2 | 3584 MB | 12 GB | 10.20.27.173 | 100.68.78.106 |

Basisinstellingen: vast IP, SSH alleen met sleutel, geen rootlogin, Docker uit de officiële apt-repository, tijdzone Europe/Brussels, ballooning uit. `bram` zit niet in de groep `docker`, dus altijd `sudo docker`.

## 4. Netwerk, DNS en Tailscale

### Labnetwerk

- `10.20.0.0/16`, gateway en DNS `10.20.0.1`.
- Toegelaten VM-adressen: **alleen 10.20.27.170 t.e.m. .179**.
- De beheerpc komt op de VM's binnen als `10.21.2.100` (via de labtunnel `wt0`).

### Namen (`*.pixelpeak.test`)

| Naam | Labclient krijgt | Tailscale-client krijgt |
|---|---|---|
| `game` | 10.20.27.173 | 100.68.78.106 |
| alle andere | 10.20.27.171 | 100.123.3.121 |

Twee dnsmasq-diensten op edge01 regelen dit: `dnsmasq-lab` (labadres) en `dnsmasq-ts` (Tailscale). Labclients moeten `10.20.27.171` als DNS gebruiken of een hosts-regel zetten.

### Tailscale

| Bron | Mag naar | Poorten |
|---|---|---|
| elk tailnetlid | `tag:edge` | tcp 80, 443, 53 en udp 53 |
| `group:minecraft-players` | `tag:game` | tcp 25565 |

Al de rest is geweigerd. Geen Tailscale SSH, geen subnetrouter, geen exit node. De volledige policy staat in [tailscale-policy.md](docs/access/tailscale-policy.md), samen met de testprofielen op de pc.

## 5. De diensten en hun verkeersketen

| Adres | Backend | Poort |
|---|---|---|
| `join.pixelpeak.test` | media01, nginx | 8081 |
| `jellyfin.pixelpeak.test` | media01, Jellyfin | 8096 |
| `admin.pixelpeak.test` | media01, adminapp | 8083 |
| `auth.pixelpeak.test` (ook HTTPS) | media01, Authentik | 9000 |
| `map.pixelpeak.test` | game01, nginx | 8082 |
| `status.pixelpeak.test` | edge01, nginx | intern |
| `game.pixelpeak.test:25565` | game01, Minecraft | rechtstreeks |

**Uitnodigingspagina:** client → Traefik → statische pagina. Geen formulier, geen database.

**Jellyfin:** client → Traefik → Jellyfin. Aanmelden via `http://jellyfin.pixelpeak.test/sso/OID/start/authentik` stuurt de browser naar `https://auth.pixelpeak.test`. Alleen `pp-media-users` komt binnen. De media is read-only gemount en speelt via direct play (geen transcoding).

**Adminapp:** client → Traefik → vraag aan de outpost → login, groep `pp-it-admins` en TOTP → adminapp. De app toont alleen de identity-headers die ze krijgt.

**Wereldkaart:** dezelfde keten, groep `pp-map-viewers`, zonder TOTP. De kaart is een statische PNG uit een eigen Python-script.

**Minecraft:** geen Traefik en geen Authentik. Vanilla 26.1.2, maximaal 5 spelers, online-mode, whitelist, RCON uit. Extern moet je in de Tailscale-groep zitten.

**Statuspagina (bonus):** elke minuut ververst; toont per dienst OK of STORING. Alleen de beheerpc mag erbij.

Het schema staat in [overview.md](docs/architecture/overview.md).

## 6. Beveiligingslagen

| Laag | Vraag | Waar |
|---|---|---|
| Netwerk | Kan ik de poort bereiken? | Tailscale-policy, iptables |
| Proxy | Waar gaat mijn verzoek heen? | Traefik |
| Identiteit | Wie ben ik, in welke groep? | Authentik |
| Applicatie | Wat mag ik? | Jellyfin, whitelist |

### Backendisolatie

Zonder filter kan iemand Traefik (en dus de login) omzeilen door rechtstreeks naar de poort te gaan. Daarom mag alleen edge01 aan poorten 8081, 8083, 8096, 9000 (media01) en 8082 (game01).

Op de backend-VM, voorbeeld voor poort 8081:

    sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 8081 --ctdir ORIGINAL -j DROP
    sudo iptables -I DOCKER-USER -s 10.20.27.171 -p tcp -m conntrack --ctorigdstport 8081 -j RETURN
    sudo netfilter-persistent save

Waarom zo ingewikkeld:
- Docker vertaalt de poort (DNAT) vóór deze keten, dus `--dport` matcht niet. Daarom `--ctorigdstport`.
- Zonder `--ctdir ORIGINAL` worden ook de antwoorden aan edge01 gedropt.
- De volgorde telt: eerst RETURN, dan DROP (`-I` zet bovenaan, dus eerst de DROP invoeren).

Dit is ook het [incidentrapport](docs/operations/incident-report.md).

### SSH

Op elke VM alleen vanaf `10.21.2.100` op het labpad:

    sudo iptables -I INPUT -i ens18 -p tcp --dport 22 ! -s 10.21.2.100 -j DROP
    sudo ip6tables -I INPUT -i ens18 -p tcp --dport 22 -j DROP
    sudo netfilter-persistent save

Krijgt je pc een ander adres, herstel dan via de Proxmox-console (zelfde eerste regel met `-D` in plaats van `-I`).

## 7. Identiteit: Authentik

`pp-` staat voor PixelPeak. Beheer: `https://auth.pixelpeak.test`, beheerder `akadmin`.

### Groepen

| Groep | Geeft toegang tot |
|---|---|
| `pp-pending-players` | niets (wacht op goedkeuring) |
| `pp-playtesters` | geen webdienst (Minecraft loopt via Tailscale en whitelist) |
| `pp-map-viewers` | wereldkaart |
| `pp-media-users` | Jellyfin |
| `pp-it-admins` | adminapp (met TOTP) |

### Testgebruikers

`pp-test-pending`, `pp-test-playtester`, `pp-test-media`, `pp-test-map`, `pp-test-itadmin`: elk in de bijpassende groep. Wachtwoorden staan alleen bij Bram.

### Levensloop van een speler

`uitgenodigd → pending → goedgekeurd → gedeactiveerd`

1. **Uitnodigen:** Directory > Invitations, flow `pp-enrollment`, eenmalig en kort geldig.
2. **Registreren:** de kandidaat krijgt een **inactief** account in `pp-pending-players`.
3. **Goedkeuren:** account activeren (Directory > Users), juiste groep toevoegen (Directory > Groups), `pp-pending-players` verwijderen. Voor Minecraft apart: Tailscale-groep en whitelist.
4. **Offboarden:** account deactiveren, groepen weghalen, uit de Tailscale-groep halen, uit de whitelist halen, **en de aanmelding in Jellyfin intrekken** (Dashboard > Apparaten; niet getest). Een lopende Jellyfin-sessie blijft anders werken.

### Noodaccount

`pp-jf-admin` is een lokaal Jellyfin-beheerdersaccount (break-glass). Het werkt ook als Authentik uit is. Zie [break-glass.md](docs/access/break-glass.md).

### Uitval van Authentik

Nieuwe logins falen, adminapp en kaart geven een fout (fail-closed), de uitnodigingspagina blijft werken.

## 8. Wat staat waar

### In de repo

| Pad | Inhoud |
|---|---|
| `edge01/` | Traefik, dnsmasq, CA-certificaat |
| `media01/` | Compose, join-page, adminapp |
| `game01/` | Compose, kaartgenerator |
| `monitoring/` | Resourcecontrole en statuspagina met systemd-bestanden |
| `scripts/` | Configuratie- en policytests |
| `.github/workflows/checks.yml` | CI bij elke push |
| `.env.example` | Welke variabelen nodig zijn |
| `docs/` | Documentatie ([inhoud](docs/README.md)) |
| `docs/project/` | START, STATUS, STAPPENPLAN en de historiek |
| `proxmox/`, `opdracht/` | VM-gegevens en de opdracht |

### Op de VM's

| VM | Pad | Wat |
|---|---|---|
| edge01 | `~/traefik/compose.yml` | Traefik en pp-status |
| edge01 | `/etc/traefik/` | `traefik.yml`, `dynamic/`, `certs/` |
| edge01 | `~/pki` | CA-sleutel |
| edge01 | `/etc/dnsmasq-*.conf` | DNS |
| edge01 | `/srv/pp-status` | gegenereerde statuspagina |
| media01 | `~/media01/` | compose, `.env`, media |
| game01 | `~/game01/` | compose, `.env`, kaart |

Docker-netwerken op media01: `media01-apps` (join, Jellyfin, adminapp), `media01-authentik` (server, worker) en `media01-db` (intern, database).

Data zit in Docker-volumes: `authentik-db`, `authentik-data`, `jellyfin-config`, `jellyfin-cache` (media01), `mc-data` (game01) en `traefik-logs` (edge01).

## 9. Wat niet in Git staat

Dit heb je extra nodig om het lab opnieuw te bouwen:

| Wat | Waar | Toelichting |
|---|---|---|
| `AUTHENTIK_SECRET_KEY`, `POSTGRES_PASSWORD` | `~/media01/.env` | genereren: `openssl rand -base64 36 \| tr -d '\n'` |
| `MC_WHITELIST` | `~/game01/.env` | spelersnamen, met komma's |
| Testvideo | `~/media01/jellyfin/media/` | `brementown-musicians.mp4`, Internet Archive |
| CA-bundel | `~/media01/jellyfin/pp-ca-bundle.crt` | zie hoofdstuk 10 |
| Privésleutels | edge01 `~/pki`, `/etc/traefik/certs` | nooit kopiëren naar Git |
| Authentik-instellingen | database | groepen, flows, apps: er is geen export of blueprint |
| Jellyfin-instellingen en SSO-plugin 3.5.2.4 | volume | bevat het client secret |
| Firewallregels | op de VM's | zie hoofdstuk 6 |
| Tailscale-policy | Tailscale-console | kopie in `docs/access/` |
| `authentik_host` van de outpost | database | via SQL gezet (decisions-log #46) |

## 10. Opnieuw opbouwen

De exacte commando's staan in het [runbook](docs/operations/installation-runbook.md). De volgorde:

| Stap | Wat | Runbook |
|---|---|---|
| 1 | VM's maken, Debian, netwerk, SSH | 1 t.e.m. 6 |
| 2 | Docker en Tailscale | 7 t.e.m. 9 |
| 3 | Traefik en DNS op edge01 | 10, 11 |
| 4 | Join-page en backendisolatie | 12 |
| 5 | Minecraft en wereldkaart | 13 t.e.m. 15 |
| 6 | Authentik: stack, groepen, enrollment | 16 t.e.m. 23 |
| 7 | Jellyfin, adminapp, SSO, TLS | 24 t.e.m. 32 |
| 8 | Forward auth en TOTP | 33 t.e.m. 40 |
| 9 | Tests en SSH-beperking | 41 t.e.m. 45 |
| 10 | Bonus: monitoring en status | [monitoring](monitoring/README.md) |

CA-bundel voor Jellyfin (media01, in `~/media01`, nadat de container eens zonder de bundel-mount draait en `pp-ca.crt` daar staat):

    sudo docker exec jellyfin cat /etc/ssl/certs/ca-certificates.crt > jellyfin/pp-ca-bundle.crt
    cat pp-ca.crt >> jellyfin/pp-ca-bundle.crt

Let op: bij een volledig nieuwe installatie bestaat dat bestand nog niet terwijl `compose.yml` het al mount. Haal de mount en `SSL_CERT_FILE` dan tijdelijk weg.

Nieuwe wereldkaart (game01, in `~/game01/world-map`, met venv en `anvil-parser2` en `Pillow`):

    sudo docker cp minecraft:/data/world/dimensions/minecraft/overworld/region region-snapshot
    venv/bin/python generate_map.py

Verwijder eerst een oude `region-snapshot`, anders komt de kopie in een submap. Door `sudo` is de kopie mogelijk van root.

## 11. Dagelijks beheer

Verbinden vanaf de pc (PowerShell):

    ssh bram@10.20.27.171
    ssh bram@10.20.27.172
    ssh bram@10.20.27.173

Op elke VM, in de map met `compose.yml` (edge01: `~/traefik`, media01: `~/media01`, game01: `~/game01`):

| Doel | Commando |
|---|---|
| Status | `sudo docker compose ps` |
| Starten of bijwerken | `sudo docker compose up -d` |
| Logs | `sudo docker compose logs --tail 50` |
| Stoppen | `sudo docker compose down` |
| Firewall bekijken | `sudo iptables -S DOCKER-USER` |
| Resourcewaarschuwingen | `sudo journalctl -t pp-resources -p warning` |

**Nooit `docker compose down -v`**: dat wist database, Jellyfin-instellingen of de Minecraft-wereld.

In totaal draaien er 10 containers: 2 op edge01, 6 op media01, 2 op game01.

**Speler toevoegen:** naam in `MC_WHITELIST` (game01, `.env`), dan `sudo docker compose up -d`, plus de Tailscale-groep.

**Nieuwe route:** `dynamic.yml` aanpassen, `scripts/test_policy.py` (lijst `known`) en `reverse-proxy.md` bijwerken.

**Nieuwe poort:** ook toevoegen in `scripts/check_config.py`, en afschermen met DOCKER-USER.

## 12. Problemen oplossen

Werk van onder naar boven: **DNS → netwerk en poort → Traefik → Authentik → applicatie.**

| Symptoom | Controleer |
|---|---|
| Naam niet gevonden | `Resolve-DnsName jellyfin.pixelpeak.test` (pc); op edge01 `systemctl status dnsmasq-lab dnsmasq-ts` |
| Geen uitvoer of timeout vanaf de pc | staat Tailscale of de labtunnel aan? `tailscale status` |
| Fout via Traefik | `sudo docker logs traefik`; draait de backend? |
| Rechtstreekse backendpoort geeft timeout | dat is de bedoeling |
| Login geweigerd | zit de gebruiker in de juiste groep en is hij actief? Events > Logs |
| Ongeldig wachtwoord bij nieuw account | account is nog inactief |
| `HTTPS required` bij Jellyfin | TLS en CA-bundel nakijken |
| SSO-gebruiker ziet geen bibliotheek | map aanvinken in de plugin, Jellyfin-gebruiker verwijderen, opnieuw inloggen |
| Admin of kaart geeft 500 | draait `authentik-server`? |
| Authentik `unhealthy` bij eerste start | migraties lopen, ongeveer 5 minuten wachten |
| Minecraft-join mislukt | versie 26.1.2? whitelist? Tailscale-groep? |
| `Permission denied` op `/app/app.py` | `chmod 755 ~/media01/adminapp` |

Meer in [moeilijkheden.md](docs/operations/moeilijkheden.md). Test altijd een toegelaten **en** een geweigerde bron, en weet welke laag weigert.

## 13. Testen en CI

**Acceptatietests:** 28 verplicht, 27 PASS, 1 FAIL. Zie [acceptance-tests.md](docs/testing/acceptance-tests.md).

| Voorvoegsel | Gaat over |
|---|---|
| PVE, MGT, SEC | resources, beheer, beveiliging |
| VPN, DNS | Tailscale en namen |
| PRX, WEB | proxy en publieke pagina |
| JEL, MAP, MC | Jellyfin, kaart, Minecraft |
| IAM, FAIL | identiteit, uitval |

**CI** (GitHub Actions): valideert de Compose-bestanden en draait `check_config.py` en `test_policy.py`. CI controleert alleen de repo, niet de draaiende VM's.

**Live test** (PowerShell, in de repo-map):

    Get-Content -Raw scripts\test_policy_live.py | ssh bram@10.20.27.172 python3 -
    Get-Content -Raw scripts\test_policy_live.py | ssh bram@10.20.27.173 python3 -

## 14. Zwakke punten en open werk

### Open

- **SEC-01 (FAIL):** de Proxmox-host (8006 en 22) is voor een gast bereikbaar. Wacht op toestemming van de docent voor een firewall. Stap 033.1.
- **T-05:** Jellyfin-aanmelding intrekken na deactivatie is niet getest.
- **Nog te doen voor de eisen:** padanalyse en zichtbaarheidstabel (6.4), CPU-limiet Minecraft (6.2), security headers, gekende proxy en accesslog (6.5), verbruik meten (4.1). Zie [STATUS](docs/project/STATUS.md).

### Bekende beperkingen

- Geen back-ups: dataverlies is blijvend (grootste risico).
- Authentik, edge01 en de Proxmox-host zijn elk een single point of failure.
- Alleen `auth.pixelpeak.test` heeft HTTPS. CA en certificaat **verlopen op 10 december 2027**.
- Minecraft is op het labpad bewust zonder VPN bereikbaar.
- Jellyfin logt het adres van edge01 in plaats van dat van de client.
- dnsmasq-lab en dnsmasq-ts botsen soms op hetzelfde pidbestand; systemd herstart vanzelf.
- Geen centrale security headers.
- Niet getest: het Tailscale-pad naar de adminapp, SSH-regels na herstart.

Alles met impact en kans: [risk-register.md](docs/testing/risk-register.md).

## 15. Verdediging

Ongeveer 20 minuten: architectuur (4), demo (8), negatieve test (5), vragen. Draaiboek: [verdediging.md](docs/architecture/verdediging.md).

**Waarom verschillende beveiligingslagen?** Elke dienst heeft een ander publiek en protocol. Een statische pagina mag publiek zijn, Jellyfin kent OIDC, de kaart heeft geen eigen login (dus forward auth) en Minecraft is geen webverkeer (dus VPN en whitelist).

**Verschil netwerktoegang en authenticatie?** Tailscale en firewall bepalen wat je bereikt, Authentik wie je bent, de applicatie of proxy wat je mag.

**Geeft registreren rechten?** Nee: het account is inactief en zonder diensten tot een beheerder goedkeurt.

**Kun je de login omzeilen met eigen headers?** Nee: Traefik vraagt Authentik en de backend aanvaardt alleen edge01.

**Waarom twee DNS-diensten?** Lab- en Tailscale-clients moeten voor dezelfde naam een ander adres krijgen.

**Waarom Minecraft niet via Traefik?** Traefik is hier als webproxy ingesteld; Minecraft gebruikt een eigen TCP-protocol.

**Wat zou je in productie doen?** Back-ups met geteste restore, redundante Authentik, TLS overal, firewall op de host, sessies intrekken bij offboarding.

Lastige fout om te vertellen: de firewallregel voor poort 8081 (zie hoofdstuk 6).
