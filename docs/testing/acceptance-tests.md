# Acceptatietests (stap 027)

Centrale testmatrix volgens opdracht sectie 7. Ik heb alle tests zelf uitgevoerd.
Samengesteld op 2026-12-22 uit het eerder verzamelde bewijs; er zijn hiervoor geen tests opnieuw uitgevoerd. SEC-02, VPN-01, VPN-04 en IAM-05 zijn daarna op 2026-12-22 uitgevoerd.
BLOCKED betekent hier: nog niet (volledig) uitgevoerd, zie het issue.

**Stand:** 27 PASS, 1 FAIL, 0 BLOCKED (samen 28).

## Overzicht

| ID | Type | Status | Issue |
|---|---|---|---|
| PVE-01 | resource | PASS | - |
| SEC-01 | negatief | FAIL | T-01 |
| SEC-02 | negatief | PASS | - |
| MGT-01 | positief | PASS | - |
| VPN-01 | positief | PASS | - |
| VPN-02 | positief | PASS | - |
| VPN-03 | negatief | PASS | - |
| VPN-04 | gelaagd | PASS | - |
| DNS-01 | positief | PASS | - |
| PRX-01 | positief | PASS | - |
| PRX-02 | negatief | PASS | - |
| PRX-03 | negatief | PASS | - |
| WEB-01 | positief | PASS | - |
| WEB-02 | segmentatie | PASS | - |
| JEL-01 | positief | PASS | - |
| JEL-02 | negatief | PASS | - |
| IAM-01 | MFA | PASS | - |
| IAM-02 | negatief | PASS | - |
| IAM-03 | enrollment | PASS | - |
| IAM-04 | negatief | PASS | - |
| IAM-05 | least privilege | PASS | - |
| IAM-06 | lifecycle | PASS | T-05 |
| MAP-01 | positief | PASS | - |
| MAP-02 | negatief | PASS | - |
| MAP-03 | segmentatie | PASS | - |
| FAIL-01 | uitval | PASS | - |
| MC-01 | positief | PASS | - |
| MC-02 | negatief | PASS | - |

## Details

### PVE-01 (PASS)

- Datum: 2026-12-04
- Identiteit en precondities: Proxmox-beheerder; drie VM's aangemaakt
- Actie: Toegewezen vCPU, RAM en disk per VM vergelijken met het budget
- Verwacht: Samen binnen 5 vCPU, 15 GB RAM en 75 GB
- Werkelijk: 5 vCPU, 10752 MB RAM, 50 GB disk. Dit zijn de toegewezen waarden. Het verbruik staat in resource-budget.md
- Bewijs: proxmox/vm-inventory.md, docs/architecture/resource-budget.md

### SEC-01 (FAIL)

- Datum: 2026-12-27
- Identiteit en precondities: Guest is elke labclient zonder Tailscale en login, behalve de beheerpc. edge01 en game01 speelden de gast; er is geen apart gasttoestel gebruikt
- Actie: TCP/22 op de drie VM's en TCP/8006 en 22 op de Proxmox-host benaderen
- Verwacht: Geen interne of managementzone bereikbaar
- Werkelijk: SSH op de drie VM's geen antwoord (exitcode 124), beheerpc werkt nog. Proxmox 8006 en 22 wel bereikbaar vanaf edge01 (exitcode 0)
- Bewijs: docs/operations/installation-runbook.md sectie 45
- Issue: T-01

### SEC-02 (PASS)

- Datum: 2026-12-22
- Identiteit en precondities: Staff: profiel 3eeb (Google). Playtester: profiel 2270 (GitHub) en pp-test-playtester
- Actie: SSH 22 op de drie VM's via Tailscale, Proxmox 8006 en de adminapp proberen
- Verwacht: Geweigerd
- Werkelijk: Poort 22 via Tailscale False op alle drie (beide profielen). Proxmox 8006 zonder NetBird-labtunnel False (profiel 2270, route via Wi-Fi). Adminapp: Toestemming geweigerd voor de playtester, en eerder voor pp-test-media. Het labpad valt onder SEC-01
- Bewijs: docs/operations/installation-runbook.md secties 33 en 44

### MGT-01 (PASS)

- Datum: voor 2026-12-07, herhaald op 2027-01-01 (hostname op de drie VM's en tegentest zonder sleutel)
- Identiteit en precondities: IT-beheerder, Linux-gebruiker bram met ed25519-sleutel
- Actie: SSH vanaf de pc naar edge01, media01 en game01; tegentest met PubkeyAuthentication=no
- Verwacht: Login met sleutel lukt, zonder sleutel geweigerd
- Werkelijk: Beheer via SSH werkt op de drie VM's; tegentest geeft Permission denied (publickey)
- Bewijs: docs/operations/installation-runbook.md sectie 6

### VPN-01 (PASS)

- Datum: 2026-12-22
- Identiteit en precondities: pp-test-media op Tailscale-profiel 3eeb (beheerder@example.com)
- Actie: Jellyfin openen via Traefik over Tailscale en aanmelden
- Verwacht: Bereikbaar, en nog altijd login via Authentik
- Werkelijk: jellyfin.pixelpeak.test wijst naar 100.123.3.121 via de Tailscale-adapter, curl 302; om 13:10:31 login en 13:10:32 authorize_application (pp-jellyfin); video speelt
- Bewijs: docs/operations/installation-runbook.md sectie 42

### VPN-02 (PASS)

- Datum: 2026-12-07
- Identiteit en precondities: Playtester: BramDeBevere@github (node bramlaptop-1)
- Actie: Test-NetConnection 100.68.78.106 -Port 25565
- Verwacht: Bereikbaar via Tailscale
- Werkelijk: Route via Tailscale, 25565 True
- Bewijs: docs/operations/installation-runbook.md sectie 13, docs/access/tailscale-policy.md

### VPN-03 (PASS)

- Datum: 2026-12-07
- Identiteit en precondities: Gebruiker zonder Minecraft-groep: Google-identiteit (node bramlaptop)
- Actie: Test-NetConnection game.pixelpeak.test -Port 25565
- Verwacht: Niet bereikbaar
- Werkelijk: game01 niet in tailscale status, 25565 False
- Bewijs: docs/operations/installation-runbook.md sectie 13, docs/access/tailscale-policy.md

### VPN-04 (PASS)

- Datum: 2026-12-22
- Identiteit en precondities: pp-test-playtester op Tailscale-profiel 2270 (BramDeBevere@github)
- Actie: Via de proxy Jellyfin openen en SSH zonder geldig account en sleutel proberen
- Verwacht: Proxy bereikbaar, Authentik weigert Jellyfin, SSH weigert
- Werkelijk: Proxy bereikbaar via Tailscale (302); Authentik: Toestemming geweigerd; 100.123.3.121:22 False; SSH naar 10.20.27.171 (labpad) zonder sleutel en met onbekende gebruiker: Permission denied (publickey)
- Bewijs: docs/operations/installation-runbook.md sectie 42

### DNS-01 (PASS)

- Datum: 2026-12-06 en 2026-12-07
- Identiteit en precondities: Tailnetclient bramlaptop (Google; voor game het GitHub-profiel)
- Actie: Resolve-DnsName voor jellyfin, map en game.pixelpeak.test
- Verwacht: Correct opgelost via Split DNS
- Werkelijk: jellyfin en map: 100.123.3.121; game: 100.68.78.106
- Bewijs: docs/access/tailscale-policy.md

### PRX-01 (PASS)

- Datum: 2026-12-10 t.e.m. 2026-12-22
- Identiteit en precondities: Per dienst de bijbehorende testgebruiker
- Actie: jellyfin, auth, admin, join en map openen via Traefik
- Verwacht: Elke naam komt bij de juiste backend
- Werkelijk: Alle vijf routes werken
- Bewijs: docs/operations/installation-runbook.md secties 28, 33, 38 en 41, docs/access/reverse-proxy.md

### PRX-02 (PASS)

- Datum: 2026-12-11
- Identiteit en precondities: Pc bramlaptop (10.21.2.100), labpad
- Actie: curl.exe -sI --max-time 3 http://10.20.27.172:8096/
- Verwacht: Geen rechtstreekse toegang
- Werkelijk: Exitcode 28, ook na herstart van media01; edge01 krijgt 302
- Bewijs: docs/operations/installation-runbook.md sectie 32

### PRX-03 (PASS)

- Datum: 2026-12-06 t.e.m. 2026-12-09
- Identiteit en precondities: Pc bramlaptop; controle op de hosts
- Actie: Poorten 8081 en 8082 vanaf de pc; hostpoorten van PostgreSQL (media01) en dashboard (edge01) nakijken
- Verwacht: Niet breed bereikbaar
- Werkelijk: 8081 en 8082: timeout; geen 5432 op media01; dashboard uit (api.dashboard false), 8080 niet gepubliceerd. 5432 en 8080 zijn op de host gecontroleerd, niet vanaf de pc geprobeerd
- Bewijs: docs/operations/installation-runbook.md secties 12, 15 en 16, docs/access/reverse-proxy.md

### WEB-01 (PASS)

- Datum: 2026-12-06 en 2026-12-10
- Identiteit en precondities: Zonder login; pc bramlaptop
- Actie: join.pixelpeak.test via Tailscale en via het labpad (Host-header naar 10.20.27.171)
- Verwacht: 200 OK zonder login
- Werkelijk: Beide paden 200 OK
- Bewijs: docs/operations/installation-runbook.md secties 12 en 26

### WEB-02 (PASS)

- Datum: 2026-12-06
- Identiteit en precondities: edge01 en pc bramlaptop
- Actie: curl naar http://10.20.27.172:8081/ vanaf beide
- Verwacht: Enkel edge01 bereikt de backend
- Werkelijk: edge01 200 OK, pc exitcode 28, ook na herstart
- Bewijs: docs/operations/installation-runbook.md sectie 12

### JEL-01 (PASS)

- Datum: 2026-12-10, herhaald 2026-12-11
- Identiteit en precondities: pp-test-media (pp-media-users)
- Actie: Aanmelden via OIDC en de testvideo afspelen
- Verwacht: Login en afspelen lukken
- Werkelijk: Bibliotheek pp-testmedia zichtbaar, video speelt
- Bewijs: docs/operations/installation-runbook.md secties 28 en 32

### JEL-02 (PASS)

- Datum: 2026-12-10
- Identiteit en precondities: pp-test-playtester (enkel pp-playtesters)
- Actie: Aanmelden bij Jellyfin via OIDC
- Verwacht: Geen toegang
- Werkelijk: Authentik: Toestemming geweigerd; geen Jellyfin-gebruiker aangemaakt
- Bewijs: docs/operations/installation-runbook.md secties 28 en 29

### IAM-01 (PASS)

- Datum: 2026-12-11 en 2026-12-20
- Identiteit en precondities: pp-test-itadmin (pp-it-admins); pp-test-media als tegentest
- Actie: admin.pixelpeak.test openen; foute en juiste TOTP-code
- Verwacht: Enkel IT-groep met TOTP
- Werkelijk: pp-test-media geweigerd; foute code geweigerd; juiste code geeft toegang
- Bewijs: docs/operations/installation-runbook.md secties 33 en 34

### IAM-02 (PASS)

- Datum: 2026-12-22
- Identiteit en precondities: Zonder login en als pp-test-itadmin
- Actie: Valse X-Authentik-headers meesturen, ook rechtstreeks naar poort 8083
- Verwacht: Forward auth niet te omzeilen
- Werkelijk: Zonder login 302; rechtstreeks exitcode 28; met login overschrijft de proxy de valse waarden
- Bewijs: docs/operations/installation-runbook.md sectie 35

### IAM-03 (PASS)

- Datum: 2026-12-09
- Identiteit en precondities: Nieuwe kandidaat met een eenmalige, kort geldige uitnodiging
- Actie: Registreren via de flow pp-enrollment
- Verwacht: Account in pp-pending-players
- Werkelijk: Inactief account met enkel pp-pending-players
- Bewijs: docs/operations/installation-runbook.md sectie 19

### IAM-04 (PASS)

- Datum: 2026-12-09
- Identiteit en precondities: Zonder account
- Actie: Hergebruikte, verzonnen en verlopen uitnodiging openen
- Verwacht: Geweigerd
- Werkelijk: Alle drie geweigerd, geen extra account
- Bewijs: docs/operations/installation-runbook.md sectie 19

### IAM-05 (PASS)

- Datum: 2026-12-22 (eerder deels 2026-12-09)
- Identiteit en precondities: pp-test-pending: actief, enkel pp-pending-players. Ingeschreven pending-accounts zijn daarnaast inactief
- Actie: Aanmelden bij Jellyfin, daarna kaart, adminapp en Authentik-beheer openen
- Verwacht: Geen Jellyfin-, kaart-, Minecraft- of beheerrechten
- Werkelijk: Jellyfin, kaart en adminapp: toegang geweigerd; /if/admin/ komt op het gebruikersdashboard met Geen beschikbare toepassingen. Minecraft niet met dit account getest: het heeft geen Tailscale-identiteit en staat niet op de whitelist (zie VPN-03)
- Bewijs: docs/operations/installation-runbook.md secties 19 en 43

### IAM-06 (PASS)

- Datum: 2026-12-09 en 2026-12-10
- Identiteit en precondities: nietmijnpp01, pp-test-media en de eigen speler Bram383383
- Actie: Goedkeuren; Authentik-groepen, Tailscale-groep en whitelist apart intrekken; sessies bekijken
- Verwacht: Enkel de bedoelde rechten wijzigen
- Werkelijk: Elke laag apart gewijzigd en hersteld (niet allemaal met hetzelfde account). Een lopende Jellyfin-sessie blijft wel werken
- Bewijs: docs/operations/installation-runbook.md secties 21, 22, 23 en 31
- Issue: T-05

### MAP-01 (PASS)

- Datum: 2026-12-22
- Identiteit en precondities: pp-test-map (pp-map-viewers)
- Actie: map.pixelpeak.test openen
- Verwacht: Kaart zichtbaar
- Werkelijk: Kaart zichtbaar
- Bewijs: docs/operations/installation-runbook.md sectie 38

### MAP-02 (PASS)

- Datum: 2026-12-22
- Identiteit en precondities: pp-test-playtester, aangemeld zonder pp-map-viewers
- Actie: map.pixelpeak.test openen
- Verwacht: Geweigerd
- Werkelijk: Toestemming geweigerd, geen kaart
- Bewijs: docs/operations/installation-runbook.md sectie 38

### MAP-03 (PASS)

- Datum: 2026-12-08 en 2026-12-22
- Identiteit en precondities: Pc bramlaptop, zonder login
- Actie: Backend 10.20.27.173:8082 rechtstreeks en via Traefik met valse headers
- Verwacht: Niet rechtstreeks bereikbaar, header niet vertrouwd
- Werkelijk: Rechtstreeks exitcode 28; via Traefik 302
- Bewijs: docs/operations/installation-runbook.md secties 15 en 39

### FAIL-01 (PASS)

- Datum: 2026-12-22
- Identiteit en precondities: authentik-server gestopt op media01
- Actie: Nieuwe Jellyfin-login, adminapp, kaart en join-pagina proberen
- Verwacht: Beveiligde diensten weigeren, join blijft bereikbaar
- Werkelijk: Jellyfin-SSO fout, admin en kaart 500, join 200; na herstart werkt alles. Op 2027-01-01 apart bekeken: een lopende Jellyfin-sessie blijft tijdens de uitval werken
- Bewijs: docs/operations/installation-runbook.md secties 41 en 46

### MC-01 (PASS)

- Datum: 2026-12-07
- Identiteit en precondities: Gewhiteliste speler Bram383383, gelicentieerde client
- Actie: Verbinden met game.pixelpeak.test
- Verwacht: Join lukt
- Werkelijk: logged in en joined the game in de serverlog
- Bewijs: docs/operations/installation-runbook.md sectie 13

### MC-02 (PASS)

- Datum: 2026-12-07
- Identiteit en precondities: Google-identiteit zonder Minecraft-groep; RCON vanaf pc, edge01 en game01
- Actie: 25565 via Tailscale en 25575 proberen
- Verwacht: Geen Minecraft, geen RCON
- Werkelijk: 25565 False; 25575 nergens bereikbaar
- Bewijs: docs/operations/installation-runbook.md secties 13 en 14

## Issues

| Issue | Tests | Wat ontbreekt of afwijkt | Terug naar stap |
|---|---|---|---|
| T-01 | SEC-01 | VM's afgeschermd. Proxmox-host (8006, 22) is voor een gast bereikbaar; niet gewijzigd omdat ik die host niet beheer | 016 |
| T-02 | SEC-02 | Opgelost op 2026-12-22 (runbook sectie 44) | 016 |
| T-03 | VPN-01, VPN-04 | Opgelost op 2026-12-22 (runbook sectie 42) | 023 |
| T-04 | IAM-05 | Opgelost op 2026-12-22 (runbook sectie 43) | 020 |
| T-05 | IAM-06 | Jellyfin-aanmelding blijft na deactivatie; intrekken via het Dashboard niet getest | 023 |
