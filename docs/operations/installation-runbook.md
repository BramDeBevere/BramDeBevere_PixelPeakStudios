# Installatierunbook

De stapnummers (zoals 023.4) komen uit mijn eigen planning.

Reproduceerbare installatie met het bewijs per stap, in volgorde van uitvoering.

## Inhoud

**Basisinstallatie, netwerk en proxy**

- [1. VM in Proxmox](#1-vm-in-proxmox)
- [2. Installatie](#2-installatie)
- [3. Netwerk](#3-netwerk)
- [4. sudo (alleen nodig bij ingesteld rootwachtwoord)](#4-sudo-alleen-nodig-bij-ingesteld-rootwachtwoord)
- [5. Updates, tijd, tekstmodus](#5-updates-tijd-tekstmodus)
- [6. SSH](#6-ssh)
- [7. Docker (officiële apt-repository, geen get.docker.com-script)](#7-docker-officiële-apt-repository-geen-getdockercom-script)
- [8. Poortinventaris](#8-poortinventaris)
- [9. Tailscale](#9-tailscale)
- [10. Traefik (edge01 only)](#10-traefik-edge01-only)
- [11. Split DNS (edge01 only)](#11-split-dns-edge01-only)
- [12. Backendisolatie (DOCKER-USER, per backend-VM)](#12-backendisolatie-docker-user-per-backend-vm)

**Minecraft en wereldkaart**

- [13. Minecraft-server op game01 (stap 015)](#13-minecraft-server-op-game01-stap-015)
- [14. Poortcontrole game01 (stap 016)](#14-poortcontrole-game01-stap-016)
- [15. Backendisolatie wereldkaart game01 (stap 018)](#15-backendisolatie-wereldkaart-game01-stap-018)

**Authentik**

- [16. Authentik + PostgreSQL op media01 (stap 019.1 en 019.2)](#16-authentik--postgresql-op-media01-stap-0191-en-0192)
- [17. Authentik-groepen (stap 020.1, 2026-12-09)](#17-authentik-groepen-stap-0201-2026-12-09)
- [18. Authentik-testidentiteiten (stap 020.2, 2026-12-09)](#18-authentik-testidentiteiten-stap-0202-2026-12-09)
- [19. Enrollmentflow pp-enrollment testen (stap 020.3 en 020.4, 2026-12-09)](#19-enrollmentflow-pp-enrollment-testen-stap-0203-en-0204-2026-12-09)
- [20. Bewijs pp-playtesters zonder toegang (stap 020.5, 2026-12-09)](#20-bewijs-pp-playtesters-zonder-toegang-stap-0205-2026-12-09)
- [21. Auditevents van activeren, groep toekennen en deactiveren (stap 021.1, 2026-12-09)](#21-auditevents-van-activeren-groep-toekennen-en-deactiveren-stap-0211-2026-12-09)
- [22. Offboarding: Authentik-groepen, Tailscale-groep en Minecraft-whitelist apart intrekken (stap 021.2, 2026-12-09 tot 2026-12-10)](#22-offboarding-authentik-groepen-tailscale-groep-en-minecraft-whitelist-apart-intrekken-stap-0212-2026-12-09-tot-2026-12-10)
- [23. Sessies na deactivatie van een testaccount (stap 021.3, 2026-12-10)](#23-sessies-na-deactivatie-van-een-testaccount-stap-0213-2026-12-10)

**Jellyfin, adminapp en forward auth**

- [24. Jellyfin-container op media01 (stap 022.1, 2026-12-10)](#24-jellyfin-container-op-media01-stap-0221-2026-12-10)
- [25. Jellyfin: library met testvideo en direct-playtest (stap 022.2 t.e.m. 022.4, 2026-12-10)](#25-jellyfin-library-met-testvideo-en-direct-playtest-stap-0222-tem-0224-2026-12-10)
- [26. Adminapp op media01 en backendisolatie van poort 8083 (stap 024.1, 2026-12-10)](#26-adminapp-op-media01-en-backendisolatie-van-poort-8083-stap-0241-2026-12-10)
- [27. Jellyfin SSO-plugin en Authentik-route voor OIDC (stap 023.1, 2026-12-10)](#27-jellyfin-sso-plugin-en-authentik-route-voor-oidc-stap-0231-2026-12-10)
- [28. Jellyfin: groepsbinding, rolcontrole, TLS voor Authentik en de logintests JEL-01 en JEL-02 (stap 023.2, 2026-12-10)](#28-jellyfin-groepsbinding-rolcontrole-tls-voor-authentik-en-de-logintests-jel-01-en-jel-02-stap-0232-2026-12-10)
- [29. Auditevents voor login, weigering en beheer (stap 023.3, 2026-12-10)](#29-auditevents-voor-login-weigering-en-beheer-stap-0233-2026-12-10)
- [30. Break-glassaccount voor Jellyfin (stap 023.4, 2026-12-10)](#30-break-glassaccount-voor-jellyfin-stap-0234-2026-12-10)
- [31. Deactivatie en bestaande sessies in Jellyfin (stap 023.5, 2026-12-10)](#31-deactivatie-en-bestaande-sessies-in-jellyfin-stap-0235-2026-12-10)
- [32. Backendisolatie van Jellyfin (poort 8096) en hertest van de logins (stap 023.6, 2026-12-11)](#32-backendisolatie-van-jellyfin-poort-8096-en-hertest-van-de-logins-stap-0236-2026-12-11)
- [33. Adminapp achter Traefik forward auth met pp-it-admins (stap 024.2, 2026-12-11)](#33-adminapp-achter-traefik-forward-auth-met-pp-it-admins-stap-0242-2026-12-11)
- [34. TOTP als step-up MFA voor de adminapp (stap 024.3, 2026-12-20)](#34-totp-als-step-up-mfa-voor-de-adminapp-stap-0243-2026-12-20)
- [35. Header-spoofingtest op de adminapp (stap 024.4, IAM-02, 2026-12-22)](#35-header-spoofingtest-op-de-adminapp-stap-0244-iam-02-2026-12-22)
- [36. Fail-closed test van de adminapp bij uitval van Authentik (stap 024.5, 2026-12-22)](#36-fail-closed-test-van-de-adminapp-bij-uitval-van-authentik-stap-0245-2026-12-22)
- [37. Forward auth op de wereldkaart (stap 025.1, 2026-12-22)](#37-forward-auth-op-de-wereldkaart-stap-0251-2026-12-22)
- [38. Toegang tot de wereldkaart per groep (stap 025.2, 2026-12-22)](#38-toegang-tot-de-wereldkaart-per-groep-stap-0252-2026-12-22)
- [39. Header-spoofingtest op de wereldkaart (stap 025.3, MAP-03, 2026-12-22)](#39-header-spoofingtest-op-de-wereldkaart-stap-0253-map-03-2026-12-22)
- [40. Fail-closed test van de wereldkaart (stap 025.4, 2026-12-22)](#40-fail-closed-test-van-de-wereldkaart-stap-0254-2026-12-22)

**Tests en afscherming**

- [41. Fail-closed test bij uitval van Authentik (stap 026, FAIL-01, 2026-12-22)](#41-fail-closed-test-bij-uitval-van-authentik-stap-026-fail-01-2026-12-22)
- [42. VPN-01 en VPN-04 via Tailscale (stap 027.2, 2026-12-22)](#42-vpn-01-en-vpn-04-via-tailscale-stap-0272-2026-12-22)
- [43. IAM-05: pending-account tegen alle beschermde diensten (stap 027.2, 2026-12-22)](#43-iam-05-pending-account-tegen-alle-beschermde-diensten-stap-0272-2026-12-22)
- [44. SEC-02: beheerinterfaces als Staff en playtester (stap 027.2, 2026-12-22)](#44-sec-02-beheerinterfaces-als-staff-en-playtester-stap-0272-2026-12-22)
- [45. SEC-01: SSH beperken tot de beheerpc (2026-12-27)](#45-sec-01-ssh-beperken-tot-de-beheerpc-2026-12-27)
- [46. Jellyfin: bekende proxy, sessie bij uitval en uitloggen (2027-01-01)](#46-jellyfin-bekende-proxy-sessie-bij-uitval-en-uitloggen-2027-01-01)

## VM-baseline (Debian 13)

## 1. VM in Proxmox
- ISO debian-13.7.0-amd64-netinst.iso (SHA-512 door Proxmox geverifieerd), opslag local-zfs
- VirtIO op vmbr0, Qemu Agent aan, ballooning uit, resources volgens resourcebudget
- Netwerkkaart tijdelijk loskoppelen (Hardware > net0 > Disconnect) vóór de eerste start,
  zodat de installer geen DHCP-adres kan nemen en het vaste adres laat invullen

## 2. Installatie
- Tekstinstaller ("Install", niet Graphical), English, Belgium, en_US.UTF-8, Belgian
- Handmatig netwerk (IP /16, gateway 10.20.0.1, DNS 10.20.0.1, domein lan); kaart opnieuw aansluiten na de domeinvraag
- Rootwachtwoord leeg laten (dan krijgt de gebruiker automatisch sudo)
- Guided, één partitie; alleen SSH server + standard system utilities (spatiebalk togglet, Enter = Continue)

## 3. Netwerk
Eerste edge01-installatie nam DHCP (10.20.234.94, buiten blok); handmatig hersteld in /etc/network/interfaces,
resolv.conf met nameserver 10.20.0.1, pakket dhcpcd-base verwijderd.

## 4. sudo (alleen nodig bij ingesteld rootwachtwoord)
su -; apt install sudo; usermod -aG sudo bram; opnieuw inloggen.

## 5. Updates, tijd, tekstmodus
sudo apt update && sudo apt full-upgrade -y
sudo timedatectl set-timezone Europe/Brussels
sudo systemctl set-default multi-user.target

## 6. SSH
ed25519-sleutel op de beheerpc, publieke sleutel in ~/.ssh/authorized_keys; /etc/ssh/sshd_config.d/10-hardening.conf
(wachtwoord-login uit, root uit). Test: ssh -o PubkeyAuthentication=no geeft "Permission denied (publickey)".

## 7. Docker (officiële apt-repository, geen get.docker.com-script)
Gevolgd: de officiële handleiding op https://docs.docker.com/engine/install/debian/. bram zit niet in groep docker, beheer via sudo docker.

## 8. Poortinventaris
sudo ss -tuln > ports-<vm>-baseline.txt (voor), -after-docker-clean.txt, -after-tailscale.txt (na).

## 9. Tailscale
curl -fsSL https://pkgs.tailscale.com/stable/debian/trixie.noarmor.gpg | sudo tee /usr/share/keyrings/tailscale-archive-keyring.gpg >/dev/null
curl -fsSL https://pkgs.tailscale.com/stable/debian/trixie.tailscale-keyring.list | sudo tee /etc/apt/sources.list.d/tailscale.list
sudo apt-get update && sudo apt-get install -y tailscale
sudo tailscale up --hostname=<vm> --advertise-tags=tag:<rol> --accept-dns=false

## 10. Traefik (edge01 only)
Zie `edge01/compose.yml`, `edge01/traefik/traefik.yml`, `edge01/traefik/dynamic.yml`. Static config (entrypoints,
file-provider) en dynamic config (routers/services per dienst) zijn bewust gescheiden bestanden.
Docker-provider is uitgeschakeld (zie decisions-log #18).

## 11. Split DNS (edge01 only)
Zie `edge01/dns/*`. Twee dnsmasq-instanties: `dnsmasq-lab` (labadres) en `dnsmasq-ts` (tailscale0).
Config en systemd-units staan in de repo; op de VM zelf staan ze op `/etc/dnsmasq-lab.conf`,
`/etc/dnsmasq-ts.conf` en `/etc/systemd/system/dnsmasq-*.service`.

## 12. Backendisolatie (DOCKER-USER, per backend-VM)
Voorbeeld media01 poort 8081 (join-page), alleen bereikbaar vanaf edge01 (10.20.27.171). Bewezen werkend op 2026-12-06, ook na een herstart van media01 (zie decisions-log #20).

Uitvoeren op de backend-VM zelf (hier `media01`, IP `10.20.27.172`, SSH-sessie als gebruiker `bram`):

    sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 8081 --ctdir ORIGINAL -j DROP
    sudo iptables -I DOCKER-USER -s 10.20.27.171 -p tcp -m conntrack --ctorigdstport 8081 -j RETURN
    sudo apt install -y iptables-persistent
    sudo netfilter-persistent save

Resultaat in `sudo iptables -S DOCKER-USER` (volgorde telt: eerst RETURN, dan DROP):

    -A DOCKER-USER -s 10.20.27.171/32 -p tcp -m conntrack --ctorigdstport 8081 -j RETURN
    -A DOCKER-USER -p tcp -m conntrack --ctorigdstport 8081 --ctdir ORIGINAL -j DROP

Waarom zo:
- Docker doet de DNAT voor de `DOCKER-USER`-keten. `--dport 8081` matcht dus nooit; `--ctorigdstport 8081` matcht de oorspronkelijke poort.
- `--ctorigdstport` geldt voor de hele verbinding, dus ook voor de antwoordpakketten van de container (bron 172.x). Zonder `--ctdir ORIGINAL` valt het SYN-ACK onder de DROP en komt ook toegelaten verkeer niet door. `--ctdir ORIGINAL` beperkt de DROP tot de heenrichting.
- Voor andere backendpoorten (game01 kaart, media01 Jellyfin/adminapp): zelfde recept, andere poort en eventueel ander toegelaten bronadres.

Bewijs (2026-12-06, na herstart van media01):
| Test | Machine | Commando | Resultaat |
|---|---|---|---|
| Positief (edge01 mag) | edge01, 10.20.27.171 | `curl -sI --max-time 3 http://10.20.27.172:8081/ \| head -1` | `HTTP/1.1 200 OK` |
| Negatief (WEB-02) | pc bramlaptop, 10.21.2.100 | `curl.exe -sI --max-time 3 http://10.20.27.172:8081/` | geen antwoord, exitcode 28 |
| WEB-01 via DNS + Traefik | pc bramlaptop, 10.21.2.100 | `curl.exe -sI --max-time 5 http://join.pixelpeak.test/` | `HTTP/1.1 200 OK` |

## 13. Minecraft-server op game01 (stap 015)

Machine: `game01`, 10.20.27.173. Bestanden: `game01/compose.yml` (in Git) en `.env` met `MC_WHITELIST` op game01 (niet in Git, voorbeeld in `.env.example`).

Starten: op game01 `cd ~/game01 && sudo docker compose up -d`. Gebruik nooit `docker compose down -v`: dat verwijdert het volume `game01_mc-data` en dus de wereld. Keuzes: decisions-log #21 t.e.m. #24.

Bewijs (2026-12-07):

| Test | Uitvoering | Resultaat |
|---|---|---|
| Limieten en instellingen | `docker exec minecraft grep ... /data/server.properties` | online-mode=true, white-list=true, enforce-whitelist=true, max-players=5, view-distance=6, simulation-distance=6, enable-rcon=false, server-port=25565 |
| Wereld overleeft herstart | testbestand in /data/world, daarna `docker compose down` en `up -d` | bestand bleef bestaan, log toont `Preparing level "world"` zonder `No existing world data` |
| Labpad | edge01: `timeout 3 bash -c '</dev/tcp/10.20.27.173/25565' && echo OPEN`; pc via tunnel `wt0`: `Test-NetConnection 10.20.27.173 -Port 25565` | OPEN, TcpTestSucceeded True |
| VPN-02 | pc, profiel BramDeBevere@github (node bramlaptop-1) | route Tailscale (100.68.78.106/32), 25565 True, 22 False, game.pixelpeak.test geeft 100.68.78.106 |
| VPN-03 | pc, Google-profiel (node bramlaptop) | game01 niet in `tailscale status`, route Wi-Fi 0.0.0.0/0, 25565 False |
| MC-01 | gelicentieerde client 26.1.2, spelersnaam Bram383383, adres game.pixelpeak.test | serverlog: `logged in`, `joined the game`, `left the game` |
| MC-02 (RCON-deel) | pc, profiel BramDeBevere@github: `Test-NetConnection 100.68.78.106 -Port 25575` | False (volledige poortcontrole in stap 016) |

Opmerkingen:
- De serverlog toont als bronadres van de speler `172.18.0.1` (de Docker-bridge), omdat Docker NAT toepast. Het echte clientpad blijkt daarom uit de clientkant (route en DNS hierboven), niet uit de serverlog.
- Testdevices: `bramlaptop` (Google-identiteit) en `bramlaptop-1` (GitHub-identiteit) zijn twee Tailscale-nodes van dezelfde fysieke pc in hetzelfde tailnet. De pc heeft daarnaast de WireGuard-tunnel `wt0` voor het labsubnet 10.20.0.0/16.
- Bij de eerste joinpoging (11:22:40) stopte de client voor het inloggen, de tweede (11:23:59) slaagde.

## 14. Poortcontrole game01 (stap 016)

Machine: `game01`, 10.20.27.173 (poortinventaris en RCON-check) + `edge01`, 10.20.27.171 en pc `bramlaptop` (labpad-tests).

Vergelijking van de bestaande poortinventarissen op game01 (`~/ports-game01-baseline.txt`, `-after-docker.txt`,
`-after-docker-clean.txt`, `-after-tailscale.txt`, `-after-minecraft.txt`), 2026-12-07:
- baseline -> na docker -> na docker-clean: geen wijziging (enkel ssh 22).
- na tailscale: enkel Tailscale-eigen poorten bijgekomen (udp 41641, tcp op tailscale0 38595/59555) - verwacht.
- na minecraft: enkel tcp 25565 (ipv4 + ipv6) bijgekomen - verwacht (decisions-log #22).
- poort 25575 (RCON) komt in geen van de vijf bestanden voor.

Bewijs:

| Test | Machine | Commando | Resultaat |
|---|---|---|---|
| RCON labpad | edge01, 10.20.27.171 | `timeout 3 bash -c '</dev/tcp/10.20.27.173/25575'` | `Connection refused` (dicht) |
| RCON labpad (pc) | pc bramlaptop (wt0-tunnel, 100.78.127.227) | `Test-NetConnection 10.20.27.173 -Port 25575` | `TcpTestSucceeded False` |
| SSH labpad (pc) | pc bramlaptop (wt0-tunnel) | `Test-NetConnection 10.20.27.173 -Port 22` | `TcpTestSucceeded True` (enkel sleutel-login mogelijk, MGT-01 al bewezen) |
| Minecraft labpad (pc) | pc bramlaptop (wt0-tunnel) | `Test-NetConnection 10.20.27.173 -Port 25565` | `TcpTestSucceeded True` (bewust, decisions-log #22/#26) |

Conclusie: geen onverwachte poorten op game01, RCON overal dicht (MC-02 gedekt). De enige "open"
afwijking (25565 bereikbaar via labpad zonder Tailscale) is een bewuste, gedocumenteerde keuze (decisions-log
#22 en #26), geen lek.

## 15. Backendisolatie wereldkaart game01 (stap 018)

Machine: `game01`, 10.20.27.173 (de regels) en `edge01`, 10.20.27.171 plus pc `bramlaptop` (de tests). Zelfde recept als sectie 12, andere poort: 8082 (nginx-container `worldmap`, gepubliceerd als `10.20.27.173:8082->80`). Beslissing: decisions-log #29.

Nulmeting voor de regels (2026-12-08): `sudo iptables -S DOCKER-USER` toonde enkel `-N DOCKER-USER` (een lege keten) en `iptables-persistent` was op game01 nog niet aanwezig (`dpkg -s` gaf "is not installed").

Uitvoeren op `game01`, IP `10.20.27.173` (SSH-sessie als gebruiker `bram`):

    sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 8082 --ctdir ORIGINAL -j DROP
    sudo iptables -I DOCKER-USER -s 10.20.27.171 -p tcp -m conntrack --ctorigdstport 8082 -j RETURN
    sudo DEBIAN_FRONTEND=noninteractive apt install -y iptables-persistent
    sudo netfilter-persistent save

Resultaat in `sudo iptables -S DOCKER-USER` (volgorde telt: eerst RETURN, dan DROP), ook na een herstart van game01 ongewijzigd en niet dubbel:

    -A DOCKER-USER -s 10.20.27.171/32 -p tcp -m conntrack --ctorigdstport 8082 -j RETURN
    -A DOCKER-USER -p tcp -m conntrack --ctorigdstport 8082 --ctdir ORIGINAL -j DROP

Controle dat de regels opgeslagen zijn: `sudo grep -c 'ctorigdstport 8082' /etc/iptables/rules.v4` geeft `2`.

Bewijs (2026-12-08):

| Test | Machine | Commando | Resultaat |
|---|---|---|---|
| Positief (edge01 mag) | edge01, 10.20.27.171 | `curl -sI --max-time 3 http://10.20.27.173:8082/ \| head -1` | `HTTP/1.1 200 OK` (voor en na herstart) |
| Negatief (MAP-03, netwerkdeel) | pc bramlaptop (tunnel wt0, bron 10.21.2.100) | `curl.exe -sI --max-time 3 http://10.20.27.173:8082/` | geen antwoord, exitcode 28 (voor en na herstart) |
| Via DNS + Traefik | pc bramlaptop | `curl.exe -sI --max-time 5 http://map.pixelpeak.test/` | `HTTP/1.1 200 OK` (voor en na herstart) |
| Regressie Minecraft (voor herstart) | pc bramlaptop | `Test-NetConnection 10.20.27.173 -Port 25565 -InformationLevel Quiet` | `True` |
| Regels na herstart | game01, 10.20.27.173 | `sudo iptables -S DOCKER-USER` | de twee 8082-regels, RETURN voor DROP, geen dubbele |

Opmerkingen:
- De regels matchen enkel poort 8082, dus Minecraft (25565) en SSH (22) worden er niet door geraakt.
- MAP-03 is hiermee enkel voor het netwerkdeel bewezen. De header-spoofingtest (zelf aangeleverde identity-header) volgt in stap 025.
- De Minecraft-poort 25565 is na de herstart van game01 niet opnieuw getest met `Test-NetConnection`; de container draaide wel (`docker ps`: minecraft Up).

## 16. Authentik + PostgreSQL op media01 (stap 019.1 en 019.2)

Machine: `media01`, 10.20.27.172, map `~/media01` (bestanden: `compose.yml` in Git, `.env` niet in Git). Keuzes: decisions-log #30 en #31.

Het `.env` maak je op de VM zelf met willekeurige waarden, zonder ze te tonen: `umask 077`, dan `printf ... "$(openssl rand -hex 32)" "$(openssl rand -hex 24)" > .env`. Controle: `ls -l .env` toont `-rw-------`, `awk -F= '{print $1, length($2)}' .env` toont 64 en 48 tekens, `sudo docker compose config --quiet` geeft geen fout. Starten: `sudo docker compose pull`, `sudo docker compose up -d`. Gebruik nooit `docker compose down -v`: dat wist de database en de Authentik-data.

Bewijs (2026-12-08):

| Controle | Resultaat |
|---|---|
| `docker compose ps` na ongeveer 5 minuten | authentik-db, authentik-server en authentik-worker (healthy), join-page ongewijzigd Up |
| `docker network inspect media01-db` | Internal true, enkel authentik-db, authentik-server en authentik-worker |
| `docker network inspect media01-authentik` | Internal false, enkel authentik-server en authentik-worker |
| `docker network inspect media01-apps` | Internal false, enkel join-page |
| `sudo ss -tuln` | geen nieuwe poorten, 5432/9000/9443 niet aanwezig op de host (de database toont enkel 5432/tcp als interne imagepoort in `docker compose ps`) |
| Logs na het opstarten | 0 workerstatus-regels en 0 error-regels in 40 seconden; 777 migraties in de database |
| `docker inspect` restart policy | unless-stopped op alle drie; geheugenlimiet nog 0 (volgt in 019.4) |

Opstartruis: de eerste 3 tot 5 minuten geeft de worker fouten omdat de server nog migreert (decisions-log #31).

### 16.1 Eerste beheerder en limieten (stap 019.3 en 019.4, 2026-12-09)

Machine: `media01`, 10.20.27.172, map `~/media01`; tunnel en browser op de pc `bramlaptop`. Keuzes: decisions-log #32.

Poort tijdelijk enkel op loopback: onder `authentik-server` staat `ports: - "127.0.0.1:9000:9000"`. Vanaf de pc: `ssh -N -L 9000:127.0.0.1:9000 bram@10.20.27.172`, daarna in Chrome `http://localhost:9000/`. Het pad `/if/flow/initial-setup/` gaf Aanvraag is geweigerd, de root-URL werkte. Het beheerderswachtwoord kies ik zelf en wordt nergens gedeeld.

| Controle | Resultaat |
|---|---|
| Dashboard na de setup | ingelogd als akadmin, 0 applicaties (verwacht bij een verse installatie) |
| Database: gebruikers en groepen | akadmin actief, groep authentik Admins heeft is_superuser (deze versie bewaart de vlag op de groep, niet op de gebruiker) |
| `ss -tuln` op media01 | enkel 127.0.0.1:9000 en 10.20.27.172:8081, geen 5432 of 9443 |
| `/-/health/ready/` op 127.0.0.1:9000 | 200 |
| Labadres 10.20.27.172:9000 vanaf media01 zelf, edge01 en de pc | geen verbinding (000) |
| Limieten (`docker inspect`) | server mem 1073741824 cpus 1.0, worker mem 805306368 cpus 0.5, database mem 402653184 cpus 0.5, join-page mem 67108864 cpus 0.25 |
| Status na herstart met limieten | database, server en worker (healthy) |
| Regressie backendisolatie | edge01 naar 10.20.27.172:8081 200 en Traefik join.pixelpeak.test 200; pc naar 8081 000; pc join.pixelpeak.test 200 |

## 17. Authentik-groepen (stap 020.1, 2026-12-09)

Machine: de pc `bramlaptop` (Chrome, via de SSH-tunnel naar `http://localhost:9000/`) en `media01`, 10.20.27.172 (databasecontrole). De Authentik-interface staat in het Nederlands; het menu is deels Engels. De groepen staan onder Map > Groepen (Engels: Directory > Groups).

Aanmaken: knop "New Groep", enkel de naam ingevuld, supergebruiker-privileges uit, geen bovenliggende groep. Groepen: `pp-pending-players`, `pp-playtesters`, `pp-map-viewers`, `pp-media-users`, `pp-it-admins`. Ook pp-it-admins krijgt geen supergebruiker-rechten: die groep geeft enkel toegang tot de adminapp (stap 024).

| Controle | Resultaat |
|---|---|
| Lijst Map > Groepen | 8 groepen: 3 standaardgroepen van Authentik en de 5 pp-groepen, alle pp-groepen 0 leden, supergebruiker Nee |
| `sudo docker exec authentik-db psql -U authentik -d authentik -c "SELECT name, is_superuser FROM authentik_core_group ORDER BY name;"` op media01 | 8 rijen, enkel authentik Admins heeft is_superuser = t, de andere zeven f |

## 18. Authentik-testidentiteiten (stap 020.2, 2026-12-09)

Machine: de pc `bramlaptop` (Chrome, via de SSH-tunnel naar `http://localhost:9000/if/admin/#/identity/users`) en `media01`, 10.20.27.172 (databasecontrole). Keuzes: decisions-log #33.

Aanmaken per gebruiker: onder Directory > Users een nieuwe gebruiker maken (wizard Create New Gebruiker), type Internal User, enkel gebruikersnaam en naam ingevuld, geen wachtwoord. Het formulier heeft geen groepenveld: open daarna de gebruiker en voeg haar toe aan een bestaande groep via het tabblad voor groepen. Gebruikers en groepen: `pp-test-pending` in `pp-pending-players`, `pp-test-playtester` in `pp-playtesters`, `pp-test-media` in `pp-media-users`, `pp-test-map` in `pp-map-viewers`, `pp-test-itadmin` in `pp-it-admins`. Geen van de vijf zit in authentik Admins.

| Controle | Resultaat |
|---|---|
| `sudo docker exec authentik-db psql -U authentik -d authentik -c "SELECT u.username, g.name FROM authentik_core_user_groups ug JOIN authentik_core_user u ON u.id = ug.user_id JOIN authentik_core_group g ON g.group_uuid = ug.group_id WHERE u.username LIKE 'pp-test-%' ORDER BY u.username, g.name;"` op media01 | 5 rijen, elke gebruiker precies een groep: pp-test-itadmin pp-it-admins, pp-test-map pp-map-viewers, pp-test-media pp-media-users, pp-test-pending pp-pending-players, pp-test-playtester pp-playtesters |
| `sudo docker exec authentik-db psql -U authentik -d authentik -c "SELECT name, is_superuser FROM authentik_core_group ORDER BY name;"` op media01 | 8 rijen, enkel authentik Admins heeft is_superuser = t, de andere zeven f |

## 19. Enrollmentflow pp-enrollment testen (stap 020.3 en 020.4, 2026-12-09)

Machine: de pc `bramlaptop` (Chrome, via de SSH-tunnel naar `http://localhost:9000/`) en `media01`, 10.20.27.172 (databasecontrole). Beslissing: decisions-log #35.

**Oorzaak van de eerste crash (AnonymousUser, group_attributes):** de Prompt Stage `pp-enrollment-prompt` had bij Validation Policies standaard 15 policies voorgeselecteerd (zelfde UI-gebrek als bij Fields). Na het leegmaken (Selected Policies: 0 items) en opslaan verdween de fout. De logs wezen naar `default-user-settings-authorization`; welke van de 15 policies precies de bron was, is niet apart getest.

| Test | Wat gedaan | Resultaat |
|---|---|---|
| IAM-03 | Registratie in een incognitovenster met een eenmalige, kort geldige uitnodiging (laatste: `pp-test-enrollment-03`) | Account `nietmijnpp01` aangemaakt, is_active = f, precies een groep: `pp-pending-players` (databasequery op media01, 1 rij). Eerdere registratie: `pp-demo-candidate11`, ook inactief |
| IAM-04 hergebruikt | Dezelfde link opnieuw geopend | Aanvraag is geweigerd, Ongeldige uitnodiging/uitnodiging niet gevonden, geen extra account |
| IAM-04 ongeldig | Link met een verzonnen token (nullen) in `?itoken=` | Dezelfde weigering |
| IAM-04 verlopen | `pp-test-enrollment-expired`, ongeveer 3 minuten geldig, na ongeveer 5 minuten geopend | Dezelfde weigering, geen extra account |
| IAM-05 (voor zover nu mogelijk) | Inloggen als `nietmijnpp01` terwijl het account inactief is | 3x Failed login (Events > Logs, stage default-authentication-password, wachtwoord gemaskeerd). Na activeren lukte inloggen, na deactiveren weer niet: de oorzaak is is_active |
| IAM-05 (vervolg) | Account tijdelijk actief, `/if/admin/` geopend | Doorverwezen naar het gebruikersdashboard met Geen beschikbare toepassingen: geen beheer, geen applicaties. Groep `pp-pending-players` heeft is_superuser = f |

Auditevents (Events > Logs): Model created door akadmin (uitnodiging), Invitation used en direct daarna Model deleted (een single-use uitnodiging ruimt zichzelf op), Model created, Model updated en User was written to voor het nieuwe account, Failed login.

Beperkingen: (1) in alle events staat als Client IP `::ffff:172.20.0.1`, waarschijnlijk de Docker-gateway en niet het IP van de pc, dus de bron is in de audit niet herleidbaar (oorzaak nog niet onderzocht). (2) IAM-05 richting Jellyfin, kaart, adminapp en Minecraft is pas volledig te bewijzen in de stappen 023 tot en met 025.

Staat na de test: `nietmijnpp01` en `pp-demo-candidate11` bestaan nog, beide inactief, bewust bewaard als bewijs.

## 20. Bewijs pp-playtesters zonder toegang (stap 020.5, 2026-12-09)

Machine: `media01`, 10.20.27.172 (databasecontrole) en de pc `bramlaptop` (Chrome, via de SSH-tunnel naar `http://localhost:9000/`). Beslissing: decisions-log #36.

Doel: aantonen dat lidmaatschap van `pp-playtesters` op zichzelf geen Jellyfin- of kaarttoegang geeft (eis 6.6). Jellyfin bestaat nog niet en de kaart heeft nog geen forward auth. Daarom is nu enkel te bewijzen dat er in Authentik niets bestaat waaraan een groep toegang kan ontlenen. De echte weigering (JEL-02 en MAP-02) volgt in de stappen 023 en 025.

| Controle | Resultaat |
|---|---|
| `sudo docker exec authentik-db psql -U authentik -d authentik -c "\dt authentik_core_app*" -c "\dt authentik_policies_policybinding*"` op media01 | Tabellen authentik_core_application, authentik_core_applicationentitlement, authentik_policies_policybinding en authentik_policies_policybindingmodel bestaan |
| `sudo docker exec authentik-db psql -U authentik -d authentik -c "SELECT count(*) AS applicaties FROM authentik_core_application;"` op media01 | 0 |
| Query met count(*) FILTER op group_id, user_id en policy_id van authentik_policies_policybinding, op media01 | aan_groep 0, aan_gebruiker 0, aan_policy 12 |
| Query die de bindings via group_id aan authentik_core_group koppelt, op media01 | 0 rijen: geen enkele groep hangt aan een binding |
| Chrome, `http://localhost:9000/if/admin/#/core/applications` (menu Applications > Applications) | Lege lijst met de tekst No objects found. |

Conclusie: er is geen applicatie en geen binding aan een groep of gebruiker, dus op 2026-12-09 kan geen enkele groep, ook `pp-playtesters` niet, toegang tot Jellyfin of de kaart geven. Dit is voorlopig bewijs. Het bewijst niet dat latere bindings juist staan.

Beperkingen en aandachtspunten:

1. De 12 bindings die enkel aan een policy hangen zijn niet onderzocht (vermoedelijk standaardbindings van Authentik, niet bevestigd). Ze hangen niet aan een groep of gebruiker.
2. De uitleg in de Authentik-interface zegt dat een applicatie zichtbaar is voor een gebruiker met toegang via policies, of wanneer de applicatie geen policies gebonden heeft. Een applicatie zonder binding is dus mogelijk voor elke ingelogde gebruiker bereikbaar (gedrag nog niet getest). In 023 en 025 moet daarom elke applicatie expliciet aan de juiste groep gebonden worden en moet de weigering getest worden met `pp-test-playtester`.
3. De `pp-test-*`-gebruikers hebben nog geen wachtwoord. Voor JEL-02 en MAP-02 stel ik lokaal zelf een wachtwoord in.

## 21. Auditevents van activeren, groep toekennen en deactiveren (stap 021.1, 2026-12-09)

Machine: `media01`, 10.20.27.172 (prompt `bram@media01:~$`, verbinden met `ssh bram@10.20.27.172` vanaf de pc `bramlaptop`) voor de databasecontrole, en de pc `bramlaptop` (Chrome, via de SSH-tunnel naar `http://localhost:9000/`) voor Events > Logs. Doel: de echte auditevents vastleggen voor de overgangen in `docs/access/enrollment-lifecycle.md` (eis 6.6, voorbereiding op IAM-06).

Events > Logs gefilterd op `nietmijnpp01` toonde de events, maar niet wat elke Model updated deed. Daarom een query op de tabel `authentik_events_event`. Het commando voor de events van `akadmin` (laatste 15 minuten, het interval werd per keer aangepast):

```bash
sudo docker exec authentik-db psql -U authentik -d authentik -c "SELECT to_char(created AT TIME ZONE 'Europe/Brussels','HH24:MI:SS') AS lokaal, action, context->'model'->>'model_name' AS model, context->'model'->>'name' AS naam, context->'http_request'->>'method' AS methode, context->'http_request'->>'path' AS pad FROM authentik_events_event WHERE created > now() - interval '15 minutes' AND \"user\"->>'username' = 'akadmin' AND action IN ('model_created','model_updated','model_deleted') ORDER BY created;"
```

| Tijd | Event | Model | Pad | Betekenis |
|---|---|---|---|---|
| 22:32:06 | model_updated | user (Niet Mijn) | PATCH `/api/v3/core/users/13/` | account geactiveerd door mij |
| 22:32:46 | model_updated | group (`pp-media-users`) | POST `.../groups/<uuid>/add_user/` | groep toegekend |
| 22:34:37 | model_updated | user (Niet Mijn) | PATCH `/api/v3/core/users/13/` | account gedeactiveerd |

Controle van de eindstand (zelfde machine, na 22:34, query op `authentik_core_user` en `authentik_core_user_groups`): `nietmijnpp01`, `is_active` = f, groepen `pp-media-users, pp-pending-players`.

Beperkingen: het event van een gebruikerswijziging bevat enkel `model` en `http_request`, geen diff. Wat er veranderde volgt uit mijn handeling en de logins eromheen. Details en open punten: `docs/access/enrollment-lifecycle.md`.

Staat na de test: `nietmijnpp01` is inactief en zit in `pp-media-users` en `pp-pending-players` (op te ruimen in 021.2).

## 22. Offboarding: Authentik-groepen, Tailscale-groep en Minecraft-whitelist apart intrekken (stap 021.2, 2026-12-09 tot 2026-12-10)

Machines: `media01`, 10.20.27.172 (databasecontrole), de pc `bramlaptop` (Chrome via de SSH-tunnel naar `http://localhost:9000/`, Tailscale-console, Minecraft-client, PowerShell) en `game01`, 10.20.27.173 (whitelist en serverlog). Beslissingen: decisions-log #37 en #38. Doel: aantonen dat de drie lagen apart worden ingetrokken (eis 6.6 punt 6 en 7, voorbereiding op IAM-06).

Testsubject: Authentik gebruikt het inactieve account `nietmijnpp01`. Dat account heeft geen Tailscale- en geen whitelistrecht, dus voor die twee lagen is de eigen speler gebruikt (Tailscale-identiteit `BramDeBevere@github`, profiel 2270, node `bramlaptop-1`, Minecraft-naam `Bram383383`). Alles is tijdelijk ingetrokken en daarna hersteld.

| Laag | Beginstand | Handeling | Resultaat |
|---|---|---|---|
| Authentik-groepen | `nietmijnpp01`, is_active = f, 2 groepen: `pp-media-users` en `pp-pending-players` | Eerst `pp-media-users` weggehaald, daarna `pp-pending-players` (Directory > Users, de gebruiker, tabblad voor groepen) | Events (Europe/Brussels): 22:45:59 en 22:46:44, beide `model_updated`, model group, POST `/api/v3/core/groups/<groep-uuid>/remove_user/`, per groep een andere uuid. Eindstand (query met LEFT JOIN op `authentik_core_user_groups`): is_active = f, 0 groepen |
| Tailscale-groep | profiel 2270: `game01` staat in `tailscale status`, `Test-NetConnection 100.68.78.106 -Port 25565` geeft True via Tailscale | Policy opgeslagen om 22:50 met `group:minecraft-players` leeg (`[]`) en de test van `BramDeBevere@github` omgekeerd (tag:game:25565 van accept naar deny) | Tailscale accepteerde de lege groep en de tests slaagden. Daarna: `game01` niet meer in `tailscale status`, route via Wi-Fi, 25565 False |
| Minecraft-whitelist | `grep -c Bram383383` gaf 1 op `/data/whitelist.json` in de container en 1 op `~/game01/.env` | Naam uit `MC_WHITELIST` in `.env` (back-up `.env.bak-021`), daarna `docker compose up -d --force-recreate minecraft` | `whitelist.json` bevat de naam niet meer (0). Join via het labadres `10.20.27.173`: `You are not white-listed on this server!`, twee keer (serverlog 22:03:57 en 22:04:32). Server bleef healthy met een lege `MC_WHITELIST` |

Herstel en bewijs daarvan: `.env` teruggezet uit de back-up (1) en `whitelist.json` weer 1 na `--force-recreate`. De oorspronkelijke policy teruggezet (het tijdstip is niet genoteerd): `game01` weer in `tailscale status`, 25565 True via Tailscale. Join met `game.pixelpeak.test`: `logged in`, `joined the game` en `left the game` (serverlog 23:20:45 tot 23:21:11), geen weigering.

Waarnemingen:

- Een groep weghalen is een eigen event op de groep (`remove_user/`), net als `add_user/` bij toekennen. Het event bevat geen diff.
- De eerste joinpogingen met `game.pixelpeak.test` gaven een timeout en lieten geen regel in de serverlog achter. Voor profiel 2270 wijst die naam naar `100.68.78.106` (Tailscale-pad), en dat pad was net dichtgezet. Dat is dus een netwerkweigering, geen whitelistweigering. Voor de whitelisttest is daarom het adres `10.20.27.173` gebruikt.
- De serverlog toont het echte clientadres: via het labpad `10.21.2.100`, via Tailscale `100.80.23.120`. Sectie 13 noemde `172.18.0.1` (Docker-bridge). Waarom het nu anders is, is niet onderzocht.
- Tijdzone: de Authentik-query is in Europe/Brussels, de serverlog waarschijnlijk in UTC (niet apart gecontroleerd). Daarmee klopt de volgorde: de weigering (22:03 in de serverlog) kwam na het opslaan van de policy (22:50 Brussels).
- Beperking: de drie lagen zijn apart bewezen, maar niet allemaal met hetzelfde account. IAM-06 is pas volledig als ook de sessies zijn onderzocht (021.3) en komt in de testmatrix (027).
- Opruimen: de back-up `~/game01/.env.bak-021` op game01 bevat een whitelistnaam, staat buiten Git en moet na de test worden verwijderd.

## 23. Sessies na deactivatie van een testaccount (stap 021.3, 2026-12-10)

Machines: `media01`, 10.20.27.172 (databasecontrole) en de pc `bramlaptop` (Chrome via de SSH-tunnel naar `http://localhost:9000/`: een normaal venster als `akadmin` en een incognitovenster als `pp-test-media`). Beslissing: decisions-log #39. Doel: onderzoeken wat er gebeurt met een lopende en een nieuwe Authentik-sessie nadat een account is gedeactiveerd (eis 6.6 punt 7, voorbereiding op IAM-06).

Testsubject: `pp-test-media` (gebruiker 9, groep `pp-media-users`). Ik zette zelf een wachtwoord (Set password, enkel bij mij). De sessiesleutel en de sessiedata zijn nooit opgevraagd, want de sleutel werkt als wachtwoord: een sessie is herkend aan de eerste 8 tekens van haar uuid. Authentik bewaart sessies in `authentik_core_session` (verloop, laatste gebruik, IP) en koppelt ze via `authentik_core_authenticatedsession` aan een gebruiker. Commando op media01 (prompt `bram@media01:~$`):

```bash
sudo docker exec authentik-db psql -U authentik -d authentik -c "SELECT u.username, left(a.uuid::text,8) AS sessie, s.expiring, to_char(s.expires AT TIME ZONE 'Europe/Brussels','DD-MM HH24:MI:SS') AS verloopt, to_char(s.last_used AT TIME ZONE 'Europe/Brussels','HH24:MI:SS') AS laatst_gebruikt, s.last_ip FROM authentik_core_authenticatedsession a JOIN authentik_core_session s ON s.session_key = a.session_id JOIN authentik_core_user u ON u.id = a.user_id ORDER BY s.last_used;"
```

Tijdlijn (Europe/Brussels, 2026-12-10, uit `authentik_events_event` en de databasecontroles):

| Tijd | Handeling of event | Resultaat |
|---|---|---|
| 00:31:55 | `model_updated`, `akadmin`, POST `/api/v3/core/users/9/set_password/` | wachtwoord van `pp-test-media` gezet |
| 00:33:03 | `login`, `pp-test-media` | sessie A begint in het incognitovenster |
| 00:34:16 | sessiequery | `pp-test-media` heeft sessie `b9d8f349` (laatst gebruikt 00:33:05, verloopt 11-12 00:33:05, `expiring` = t) |
| 00:35:29 | `model_updated`, `akadmin`, PATCH `/api/v3/core/users/9/` | account gedeactiveerd |
| 00:35:59 | telling van de sessies | `is_active` = f, 0 sessies |
| 00:37:22 | `login_failed`, `pp-test-media` | nieuwe login geweigerd |
| 00:37:53 | telling van de sessies | nog steeds 0. Sessie A in de browser stuurde terug naar het inlogscherm (mijn waarneming) |
| 00:38 | account opnieuw geactiveerd (tijd niet uit een event) | `is_active` = t |
| 00:39:19 | nieuwe login door mij | nieuwe sessie `baabc1f5`, een ander id dan `b9d8f349` |

Conclusies:

- **Lopende sessie:** na de deactivatie is ze uit de database verdwenen, tussen 00:35:29 (PATCH) en 00:35:59 (0 sessies), en de browser keerde terug naar het inlogscherm. Dat het door de deactivatie komt, volgt uit de volgorde 00:34:16 (1 sessie), 00:35:29 (PATCH), 00:35:59 (0 sessies) en niet uit een event.
- **Nieuwe sessie:** een login na de deactivatie wordt geweigerd en geeft het event `login_failed`.
- **Heractivatie:** de oude sessie is niet teruggekomen, een nieuwe login gaf een nieuwe sessie. Ik logde in voor de telling, dus dit volgt uit 0 sessies na de deactivatie en het nieuwe id, niet uit een aparte verversing van sessie A na de heractivatie.

Waarnemingen:

1. Sessieduur: bij elke rij ligt `verloopt` 24 uur na `laatst_gebruikt` en is `expiring` = t. Afgeleid, want de datum van `laatst_gebruikt` is niet getoond.
2. Er stonden 7 sessies van `akadmin`, de oudste verloopt pas op 10-12 01:13. Sessies verdwijnen dus niet bij een nieuwe login, enkel bij verval of (zoals hier) bij deactivatie.
3. Het verdwijnen van de sessie laat geen eigen event achter: in de query over de laatste 20 minuten (login, login_failed, logout, model_updated, model_deleted) staat geen `logout` en geen `model_deleted`. De audit toont enkel de PATCH. Dat de sessie weg is, is alleen zichtbaar in de sessietabel.
4. `last_ip` is `::ffff:172.20.0.1`, zoals in sectie 19: de bron is niet herleidbaar.
5. Klok: ik noteerde de login om 0:32 en de deactivatie tussen 0:35 en 0:36, de database toont 00:33:03 en 00:35:29. Dat past binnen ongeveer een minuut.

Beperkingen:

1. Enkel Authentik-sessies zijn onderzocht. Sessies en tokens van applicaties (Jellyfin via OIDC, de proxy-outpost met de tabel `authentik_providers_proxy_proxysession`, Traefik) zijn aparte zaken en volgen in 023.5, 024 en 026. Er bestaan nu geen applicaties.
2. Hoe Authentik de sessie verwijdert, is niet onderzocht.
3. Enkel deactiveren via de webinterface is getest. Of het weghalen van een groep een lopende sessie raakt, is niet getest.

Staat na de test: `pp-test-media` is actief en heeft een wachtwoord (enkel bij mij). Er loopt een sessie `baabc1f5` in het incognitovenster, die verloopt 24 uur na het laatste gebruik of eerder bij uitloggen.

## 24. Jellyfin-container op media01 (stap 022.1, 2026-12-10)

Machine: `media01`, 10.20.27.172, map `~/media01` (bestand: `compose.yml` in Git). Keuze: decisions-log #40.

Container `jellyfin` toegevoegd aan `media01/compose.yml` op het netwerk `media01-apps`, met `mem_limit: 1024m`, `cpus: 1.0`, `restart: unless-stopped`. Mediamap `./jellyfin/media` read-only gemount op `/media`, configuratie en cache in named volumes `jellyfin-config`/`jellyfin-cache`. Poort 8096 enkel gepubliceerd op het labadres (`10.20.27.172:8096:8096`), nog geen OIDC (dat volgt in stap 023).

Bewijs (2026-12-10):

| Controle | Resultaat |
|---|---|
| `docker compose ps jellyfin` | `Up` |
| `docker inspect jellyfin --format '{{.HostConfig.Memory}} {{.HostConfig.NanoCpus}}'` | `1073741824 1000000000` (1024m / 1.0 cpu) |
| `docker exec jellyfin mount \| grep /media` | `/dev/sda1 on /media type ext4 (ro,relatime,errors=remount-ro)` -- read-only bevestigd in de mount-namespace van de container (een `mount` op de VM zelf toont een bind-mount niet) |
| `ss -tuln \| grep 8096` | enkel `10.20.27.172:8096` (geen `0.0.0.0`/`*`); dekt meteen ook 022.3 |

Afgerond in sectie 25 (022.2 t.e.m. 022.4).


## 25. Jellyfin: library met testvideo en direct-playtest (stap 022.2 t.e.m. 022.4, 2026-12-10)

Machine: `media01` (10.20.27.172) en de pc `bramlaptop`. Keuze: decisions-log #41.

**Bron (022.2).** Het voorbeeld uit eis 6.8: `https://archive.org/download/pdcartooncollection/Brementown%20Musicians%20UB%20Iwerks%20ComiColor.mp4`. Vooraf gecontroleerd met een HEAD-verzoek vanaf media01 (HTTP 200, Content-Length 69553394), daarna met curl gedownload naar `~/media01/jellyfin/media/brementown-musicians.mp4` (rechten 644, eigenaar `bram`) op 2026-12-10T00:05:03Z (01:05 lokale tijd). De map is enkel een bind mount, het bestand staat niet in Git (`*.mp4` staat in `.gitignore`).

| Gegeven | Waarde |
|---|---|
| Grootte | 69553394 bytes (66,3 MiB), ruim onder de limiet van 1 GB |
| SHA-256 | `1f2b214ad77b304330fd9d139b81dda9f8e60893a996935db7f0a8d42cca6c5e` |
| Type (`file`) | ISO Media, MP4 Base Media v1 |
| Codecs (Playback Info) | H264 Main, AAC LC, 628x480, 1,1 Mbps |
| Licentie | het Internet Archive-item `pdcartooncollection` (PD Cartoon Collection, publicdate 2015-03-27) geeft `licenseurl` http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark 1.0). Let op: dit is de licentie op itemniveau, per bestand is ze niet apart nagekeken |

**Jellyfin-setup (022.2).** Startwizard doorlopen in Chrome op `http://10.20.27.172:8096` (labpad: de pc bereikt poort 8096 tijdelijk rechtstreeks, tot de backendisolatie van 023.6). Lokale beheerder `pp-jf-admin` (wachtwoord enkel bij mij, niet in de repo). Library `pp-testmedia`, inhoudstype Home Videos and Photos, map `/media`. Remote connections aan en automatic port mapping (UPnP) uit (niet apart gecontroleerd). `/System/Info/Public` gaf `StartupWizardCompleted:false` voor en `true` na de wizard, ik zag de video in de library. De ServerName is nog de container-id (`3be0b2d01464`), cosmetisch.

**Bewijs direct play en poort (022.3 en 022.4, 2026-12-10).**

| Controle | Resultaat |
|---|---|
| `sudo docker exec jellyfin ls -l /media` | enkel `brementown-musicians.mp4`, 69553394 bytes, eigenaar 1000:1000 |
| Playback Info in Chrome (Html Video Player) | afspeelmethode Direct afspelen, protocol http, 0 verloren en 0 beschadigde frames |
| `sudo docker exec jellyfin ls -A /cache/transcodes` | leeg |
| `pgrep -a ffmpeg` op media01 | geen regel, `exitcode=1`. Uitgevoerd tijdens het afspelen; dat de video op dat moment nog liep is niet apart bevestigd |
| `sudo ss -tuln \| grep 8096` | lokaal adres enkel `10.20.27.172:8096` (022.3) |
| `sudo docker exec jellyfin mount \| grep /media` | `/dev/sda1 on /media type ext4 (ro,relatime,errors=remount-ro)` |

**Correcties.** Een eerste controle met `ps aux | grep -c "[f]fmpeg"` in de container was ongeldig: `ps` bestaat niet in de Jellyfin-image, de `0` kwam uit een mislukte opdracht en telt niet als bewijs (vervangen door `pgrep` op de host). In de uitvoer van `ss -tuln` staat `0.0.0.0:*` in de kolom van het peer-adres, enkel het lokale adres telt.

**Resultaat.** 022.2, 022.3 en 022.4 voldaan: Jellyfin draait, speelt de testvideo via direct play en poort 8096 staat enkel op het labadres. Nog niet gedaan: backendisolatie van 8096 (PRX-02, 023.6), de Traefik-route `jellyfin.pixelpeak.test` en de OIDC-koppeling (023).

## 26. Adminapp op media01 en backendisolatie van poort 8083 (stap 024.1, 2026-12-10)

Machine: `media01`, 10.20.27.172, map `~/media01`; tests vanaf `edge01` (10.20.27.171) en de pc `bramlaptop`. Keuze: decisions-log #42.

Container `adminapp` (python:3.13-alpine) draait de meegeleverde `opdracht/app.py` ongewijzigd (SHA-256 `671af282510157f88f03b5e2dbf24797b58f392b83633841a4c62a2606e67b9e`, identiek in `opdracht/`, `media01/adminapp/` en op media01). De map `./adminapp` staat read-only op `/app`, netwerk `media01-apps`, `mem_limit: 128m`, `cpus: 0.25`, `read_only: true`, gebruiker 65534, `cap_drop: ALL`, `no-new-privileges`, healthcheck op `/healthz`, `restart: unless-stopped`. Poort 8083 enkel op het labadres (`10.20.27.172:8083:8080`). Bestanden gekopieerd met `scp.exe` vanaf de pc.

Backendisolatie: het recept uit sectie 12 met poort 8083, uitgevoerd op media01:

    sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 8083 --ctdir ORIGINAL -j DROP
    sudo iptables -I DOCKER-USER -s 10.20.27.171 -p tcp -m conntrack --ctorigdstport 8083 -j RETURN
    sudo netfilter-persistent save

Resultaat in `sudo iptables -S DOCKER-USER`: eerst de RETURN en de DROP voor 8083, daarna die voor 8081.

Bewijs (2026-12-10):

| Controle | Machine | Resultaat |
|---|---|---|
| `docker compose config --quiet`, `sha256sum`, `wc -c` | media01 | CONFIG_OK, compose.yml 4825 bytes, app.py 3998 bytes, hash identiek |
| `docker inspect adminapp` | media01 | `mem=134217728 cpu=250000000 ro=true user=65534:65534 restart=unless-stopped` |
| `docker compose ps adminapp` | media01 | `Up (healthy)`, `10.20.27.172:8083->8080/tcp` |
| `sudo ss -tuln \| grep 8083` | media01 | enkel `10.20.27.172:8083` |
| `curl -sI http://10.20.27.172:8083/` | edge01, 10.20.27.171 | `HTTP/1.0 200 OK` |
| `curl.exe -sI --max-time 3 http://10.20.27.172:8083/` | pc bramlaptop, 10.21.2.100 | geen antwoord, exitcode 28 |
| Na herstart van media01: `docker compose ps` | media01 | alle zes containers Up, adminapp en Authentik (healthy) |
| Na herstart: `sudo iptables -S DOCKER-USER` | media01 | de vier regels (8083 en 8081) staan er nog |
| Na herstart: 8083, 8081 en Traefik `join` (Host-header) | edge01 | drie keer 200 OK |
| Na herstart: 8083 en 8081 | pc bramlaptop | beide exitcode 28 |
| `join.pixelpeak.test` (regressie) | pc bramlaptop | 200 OK, DNS 100.123.3.121; via het labpad 10.20.27.171 met Host-header ook 200 |

**Fout onderweg.** De container herstartte eerst voortdurend met `Permission denied` op `/app/app.py`: `scp -r` maakte `~/media01/adminapp` aan met rechten 700 (eigenaar `bram`) en de container draait als gebruiker 65534. Bevestigd met `ls -ldn` (`drwx------`), opgelost met `chmod 755 ~/media01/adminapp` en `docker compose up -d --force-recreate adminapp`.

**Beperkingen.** (1) De voor-meting vanaf de pc ontbreekt: dat commando is per ongeluk op media01 uitgevoerd (`command not found`) en de regels stonden daarna al. Het bewijs is de na-test, positief en negatief, ook na een herstart. (2) De eerste regressietest van `join.pixelpeak.test` vanaf de pc gaf geen uitvoer omdat Tailscale na een herstart van de pc nog uit stond; na het aanzetten gaf hij 200. Het actieve profiel op de pc was `BramDeBevere@` (de node `bramlaptop-1`, GitHub-identiteit). (3) De adminapp heeft nog geen Traefik-route en geen forward auth (024.2); ze is alleen bereikbaar vanaf edge01. De app neemt een zelfgezette `X-Authentik-Username` blind over (lokaal getest), dus rechtstreekse toegang blijft dicht tot 024.4 het bewijst.

## 27. Jellyfin SSO-plugin en Authentik-route voor OIDC (stap 023.1, 2026-12-10)

Machines: `media01` (10.20.27.172), `edge01` (10.20.27.171) en de pc `bramlaptop` (Chrome en PowerShell). Keuze: decisions-log #43. De pluginversie koos ik met de AI-assistent. De docent liet de keuze later vrij (decisions-log #50).

**Pluginkeuze.** De manifest van 9p4 (`https://raw.githubusercontent.com/9p4/jellyfin-plugin-sso/manifest-release/manifest.json`, opgehaald met curl op media01) geeft targetAbi `10.9.0.0` voor 3.5.2.4 en `10.11.0.0` voor 4.0.0.3 en 4.0.0.4. Jellyfin blijft daarom op 10.10.7 met plugin 3.5.2.4. De repository met die manifest is toegevoegd in Jellyfin (Dashboard, Plugins) en versie 3.5.2.4 is bewust gekozen in de Catalogue.

**Netwerk.** Authentik moet voor de browser en voor de Jellyfin-container op hetzelfde adres bereikbaar zijn: `http://auth.pixelpeak.test`. (1) DOCKER-USER-regels voor poort 9000 op media01, zelfde recept als sectie 12 en 26: `sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 9000 --ctdir ORIGINAL -j DROP`, daarna `sudo iptables -I DOCKER-USER -s 10.20.27.171 -p tcp -m conntrack --ctorigdstport 9000 -j RETURN` en `sudo netfilter-persistent save`. Eerst de afscherming en pas daarna de poort, zodat die nooit even open stond. (2) `media01/compose.yml` (5116 bytes): authentik-server publiceert naast `127.0.0.1:9000` nu ook `10.20.27.172:9000`, en de jellyfin-service kreeg `extra_hosts` met `auth.pixelpeak.test:10.20.27.171`, omdat het lab-DNS .test niet kent. (3) `edge01/traefik/dynamic.yml` (638 bytes): router `auth` (Host `auth.pixelpeak.test`, entrypoint web) naar service `auth-svc` op `http://10.20.27.172:9000`, zonder forward auth. Op edge01 eerst vergeleken met de live versie (diff: enkel de twee nieuwe blokken) en daarna geinstalleerd met `sudo install -m 644` in `/etc/traefik/dynamic/dynamic.yml`. Traefik las het zelf opnieuw in.

**Authentik.** Applicatie `pp-jellyfin` (aangemaakt met Create with Provider) met provider `pp-jellyfin`: OAuth2/OpenID, Client type Confidential, Client ID `pp-jellyfin`, Invalidation Flow `default-provider-invalidation-flow` (Logged out of application), Authentication Flow leeg. Redirect-URI `http://jellyfin.pixelpeak.test/sso/OID/redirect/authentik` met matching mode Strict (de wizard toonde de regel tweemaal). Het client secret staat enkel in Authentik en in de plugin, niet in Git of in een chat.

**Plugininstellingen** (Dashboard, Plugins, SSO-Auth, herstart nodig): provider `authentik`, OID Endpoint `http://auth.pixelpeak.test/application/o/pp-jellyfin`, Client ID `pp-jellyfin`, Enabled aan, Disable OpenID HTTPS Discovery (Insecure) aan omdat er geen TLS is (bonus, sectie 13), validatie van endpoints en issuer blijft aan. Roles, Admin Roles, Role Claim, folderinstellingen en extra scopes zijn leeg: dat is stap 023.2. Er is dus nog geen groepscontrole.

Bewijs (2026-12-10):

| Controle | Machine | Resultaat |
|---|---|---|
| manifest opgehaald met curl (version en targetAbi uitgelezen) | media01 | 3.5.2.4 heeft 10.9.0.0, 4.0.0.3 en 4.0.0.4 hebben 10.11.0.0, 3.5.2.3 en lager hebben 10.8.0.0 |
| logregels na installatie en herstart | media01 | `Plugin installed: SSO Authentication 3.5.2.4` en `Loaded plugin: SSO-Auth 3.5.2.4`, geen foutregels |
| `sudo iptables -S DOCKER-USER` | media01 | RETURN voor 10.20.27.171 en DROP voor 9000 staan boven die van 8083 en 8081 |
| `docker compose config --quiet`, `wc -c compose.yml`, `docker compose up -d` | media01 | CONFIG_OK, 5116 bytes, enkel authentik-server en jellyfin opnieuw gestart, alle zes de containers Up, Authentik en Jellyfin (healthy) |
| `sudo ss -tuln` voor 9000 en 8096 | media01 | 9000 op 127.0.0.1 en op 10.20.27.172, 8096 enkel op 10.20.27.172 |
| `curl -sI --max-time 5 http://10.20.27.172:9000/` | edge01 | `HTTP/1.1 302 Found`, server uvicorn |
| `curl.exe -sI --max-time 3 http://10.20.27.172:9000/` | pc bramlaptop | geen antwoord, exitcode 28 |
| `diff` van de live en de nieuwe dynamic.yml | edge01 | enkel de blokken `auth:` en `auth-svc:` |
| `curl -sI` met Host-header voor auth, join en map op 127.0.0.1 | edge01 | auth 302, join 200, map 200 |
| `curl.exe -sI http://auth.pixelpeak.test/` | pc bramlaptop | 302 met Location `/flows/-/default/authentication/?next=/` |
| `grep auth.pixelpeak.test /etc/hosts` en `curl -sI http://auth.pixelpeak.test/` in de container | media01 (docker exec jellyfin) | `10.20.27.171 auth.pixelpeak.test` en 302 |
| `.well-known/openid-configuration` van pp-jellyfin, vanuit de container | media01 | JSON met issuer `http://auth.pixelpeak.test/application/o/pp-jellyfin/` en endpoints op auth.pixelpeak.test |
| `SSO-Auth.xml` zonder de secretregel | media01 | provider authentik, endpoint, Client ID, Enabled true, DisableHttps true, validatie aan, Roles leeg |
| `grep -o` op OidSecret met `wc -c` | media01 | 140 (zonder de waarde te tonen) |

**Beperkingen.** (1) Er is nog geen login getest en nog geen Traefik-route `jellyfin.pixelpeak.test`, dus de redirect-URI is nog niet doorlopen. (2) De dubbele redirect-regel in de provider is niet opgeruimd (geen extra toegang, ze moet exact matchen). (3) De scopes in de provider zijn niet apart gecontroleerd; de plugin vraagt de standaardscopes (OidScopes leeg) en of de groepsclaim in de respons zit, is nog niet onderzocht. (4) Zonder TLS reizen de OIDC-gegevens onversleuteld over het lab- en tailnetpad; aanvaard als lab-beperking tot de bonus (034.1). (5) Het secret is enkel op lengte gecontroleerd (140 min 12 voor het element en het regeleinde geeft 128 tekens, afgeleid), niet op juistheid; een echte login volgt in 023.2. (6) Poort 8096 is nog rechtstreeks bereikbaar (023.6). (7) De basis-URL van Authentik staat nog op `http://localhost:9000` en is niet aangepast, onzeker of dat nodig is.

## 28. Jellyfin: groepsbinding, rolcontrole, TLS voor Authentik en de logintests JEL-01 en JEL-02 (stap 023.2, 2026-12-10)

Machines: `media01` (10.20.27.172), `edge01` (10.20.27.171) en de pc `bramlaptop` (Chrome en PowerShell). Beslissing: decisions-log #44. Eisen: opdracht 6.8 en 6.6.

**Aanpak in volgorde.** (1) De applicatie `pp-jellyfin` in Authentik aan de groep `pp-media-users` gebonden (Applications > Applications > pp-jellyfin, tabblad Policy / Group / User Bindings, binding van het type Group, negate uit, order 0). (2) Gecontroleerd dat de groepsclaim bestaat: de scope-mapping `profile` bevat `groups` en is aan de provider gekoppeld. (3) In de Jellyfin SSO-plugin (Settings, eerst Load Provider, dan wijzigen) voor provider `authentik`: Roles `pp-media-users`, Role Claim `groups`, Enable Authorization by Plugin aan, onder Enabled Folders enkel `pp-testmedia`, Enable All Folders uit, Admin Roles leeg. (4) Traefik-route `jellyfin.pixelpeak.test` naar `http://10.20.27.172:8096` (dynamic.yml). (5) De eerste login mislukte met `HTTPS required`: de plugin weigert een http-endpoint ook als Disable OpenID HTTPS Discovery aanstaat. Daarom TLS voor `auth.pixelpeak.test` met een eigen interne CA (recept hieronder). (6) Logintests JEL-01 en JEL-02.

**TLS-recept (edge01, map `~/pki`, sleutels nooit in Git of chat):**

```
openssl req -x509 -newkey rsa:3072 -nodes -keyout pp-ca.key -out pp-ca.crt -days 365 -subj "/CN=PixelPeak Lab CA" -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign"
openssl req -newkey rsa:2048 -nodes -keyout auth.key -out auth.csr -subj "/CN=auth.pixelpeak.test"
printf "subjectAltName=DNS:auth.pixelpeak.test\nbasicConstraints=CA:FALSE\nkeyUsage=digitalSignature,keyEncipherment\nextendedKeyUsage=serverAuth\n" > auth.ext
openssl x509 -req -in auth.csr -CA pp-ca.crt -CAkey pp-ca.key -CAcreateserial -out auth.crt -days 365 -extfile auth.ext
```

Daarna `auth.crt` (644) en `auth.key` (600, eigenaar root) naar `/etc/traefik/certs` op edge01, de mount `/etc/traefik/certs:/etc/traefik/certs:ro` in `edge01/compose.yml`, in `dynamic.yml` de router `auth-secure` (entrypoint `websecure`, `tls: {}`) en een blok `tls.certificates`. Het openbare CA-certificaat staat in de repo als `edge01/tls/pp-ca.crt`. Voor Jellyfin een bundel maken met `sudo docker exec jellyfin cat /etc/ssl/certs/ca-certificates.crt > jellyfin/pp-ca-bundle.crt` en `cat pp-ca.crt >> jellyfin/pp-ca-bundle.crt` (afgeleid bestand, niet in Git), in `media01/compose.yml` gemount op `/etc/ssl/pp-ca-bundle.crt` met `SSL_CERT_FILE` naar dat bestand. Enkel de eigen CA gebruiken zou de metadata-plugins breken, vandaar het bundel.

Bewijs (2026-12-10; de logtijden van Jellyfin zijn UTC, afgeleid uit een herstart om 12:08 UTC die om 13:08 lokaal gebeurde; de Authentik-events hieronder staan in lokale tijd):

| Controle | Machine | Resultaat |
|---|---|---|
| query op `authentik_policies_policybinding` gekoppeld aan `authentik_core_application` | media01 | voor: `pp-jellyfin` 0 bindings. Na: 1 binding op groep `pp-media-users`, negate f, enabled t, order 0 |
| scope-mappings met `groups` in de expressie, en de mappings van provider `pp-jellyfin` | media01 | enkel `profile` bevat `groups`; de provider heeft `email`, `openid` en `profile` |
| `SSO-Auth.xml` zonder de secretregel | media01 | blok `authentik`: Enabled true, EnableAuthorization true, Roles `pp-media-users`, RoleClaim `groups`, EnableAllFolders false, EnabledFolders 1 map, DisableHttps false, OidEndpoint met `https://`. Secretlengte 152 (volledige regel: 128 tekens plus 24 voor de tags en het regeleinde), onveranderd |
| `curl -sI -H "Host: ..." http://127.0.0.1/` voor jellyfin, join, map en auth | edge01 | 302, 200, 200, 302 (ook na de herstart van Traefik) |
| Jellyfin-log bij `GET /sso/OID/start/authentik` (12:12 en 12:13 UTC) | media01 | `Error loading discovery document ... HTTPS required` terwijl DisableHttps true stond |
| `openssl verify -CAfile pp-ca.crt auth.crt` en `openssl x509 ... -ext subjectAltName` | edge01 | `auth.crt: OK`, issuer `PixelPeak Lab CA`, geldig 2026-12-10 tot 2027-12-10, `DNS:auth.pixelpeak.test` |
| `openssl x509 -noout -fingerprint -sha256` op het CA-certificaat | edge01 en media01 | identiek: AD:F0:47:0F:68:44:29:BB:AA:5F:EA:57:F0:C0:83:3F:B9:ED:B7:90:26:61:B6:11:D3:D3:95:E0:FF:7F:34:70 |
| `curl -sI --cacert pp-ca.crt --resolve auth.pixelpeak.test:443:127.0.0.1 https://auth.pixelpeak.test/` | edge01 | `HTTP/2 302` |
| `docker exec jellyfin curl -sI --cacert /etc/ssl/pp-ca-bundle.crt https://auth.pixelpeak.test/` | media01 | `HTTP/2 302`; `SSL_CERT_FILE` staat goed in de container |
| JEL-01: login via `http://jellyfin.pixelpeak.test/sso/OID/start/authentik` met `pp-test-media`, nieuw incognitovenster | pc bramlaptop | na de certificaatwaarschuwing en de Authentik-login terug in Jellyfin. Log: `SSO user pp-test-media ... creating...` en `Auth request created...`. Eerste keer een lege lijst (geen maprechten); na het aanvinken van `pp-testmedia`, het verwijderen van de Jellyfin-gebruiker en een nieuwe login: bibliotheek `pp-testmedia` zichtbaar en `brementown-musicians` speelt af (door mij gezien, screenshot) |
| JEL-02: login met `pp-test-playtester` (lid van enkel `pp-playtesters`) | pc bramlaptop | Authentik toont Toestemming geweigerd / Verzoek is geweigerd, de gebruiker komt niet in Jellyfin |
| Jellyfin-log van de laatste 10 minuten, geteld met `grep -ci pp-test-playtester` | media01 | 0 (er is geen Jellyfin-gebruiker aangemaakt) |
| Authentik-events van `pp-test-playtester` (query op `authentik_events_event`) | media01 | enkel `password_set` (13:39:45) en `login` (13:40:20); geen apart event voor de weigering zichtbaar |

**Beperkingen.**

1. De weigering bij JEL-02 komt van de Authentik-binding (eerste laag). De rolcontrole in de plugin is niet apart getest, dus niet bewezen dat die ook zou weigeren als de binding ontbrak. Dat `pp-test-media` wel binnenkwam met Roles ingevuld wijst erop dat de groepsclaim in de respons zit (afgeleid).
2. Het weigeringsevent is niet gevonden in de Authentik-events van `pp-test-playtester` (enkel password_set en login). Waar de weigering terug te vinden is, hoort bij 023.3.
3. De waarschuwing `User ... was found with invalid/missing Authentication Provider ... Assigning user to InvalidAuthProvider` verschijnt bij elke SSO-login. Login en afspelen werken. Niet onderzocht (vermoedelijk gedrag van de plugin).
4. Dat plugin 3.5.2.4 het vinkje Disable OpenID HTTPS Discovery negeert is een sterk vermoeden (dezelfde melding in een issue van de plugin, broncode niet gelezen); de werkende login over https ondersteunt het.
5. Er staat nog een tweede, uitgeschakeld item met een lege naam (`<string />`) in `SSO-Auth.xml`, ontstaan doordat de instellingen eerst zonder Load Provider zijn opgeslagen. Niet opgeruimd.
6. De http-router `auth` bestaat nog naast `auth-secure`: de Authentik-loginpagina is dus nog via http bereikbaar. De browser toont een certificaatwaarschuwing omdat de pc de CA niet vertrouwt (doorgeklikt). Het certificaat verloopt op 2027-12-10.
7. Poort 8096 is nog rechtstreeks bereikbaar (023.6). `jellyfin.pixelpeak.test` zelf draait over http; de redirect-URI blijft http.
8. De live `compose.yml` van Traefik (map `/home/bram/traefik` op edge01) week af van de repo: ze had een mount op `/var/run/docker.sock`. Bij het uitrollen van de certificatenmount is ze gelijkgetrokken met de repo, de docker.sock-mount is verdwenen (de Docker-provider staat uit, #18). Reservekopie: `/home/bram/traefik/compose.yml.voor-certs`.
9. De Jellyfin-gebruiker `pp-test-media` is eenmalig verwijderd en opnieuw aangemaakt via SSO, zodat de nieuwe maprechten gelden.

## 29. Auditevents voor login, weigering en beheer (stap 023.3, 2026-12-10)

Machine: `media01` (10.20.27.172, prompt `bram@media01:~$`). Eis: opdracht 6.8, login-, deny- en beheerwijzigingen zijn terug te vinden in de audit events. Geen nieuwe beslissing, er is enkel onderzocht.

Drie bronnen, alle op media01: (1) de tabel `authentik_events_event`, opgevraagd met `sudo docker exec authentik-db psql -U authentik -d authentik -c "..."` en tijden in Europe/Brussels (zelfde opzet als sectie 21): eerst alle events behalve model_created, model_updated en model_deleted van de laatste 24 uur, daarna de beheerevents van `akadmin` voor de modellen `application`, `oauth2provider` en `policybinding`; (2) `sudo docker logs authentik-server --since ... --until ...`, tijden in UTC (de login van 13:40:20 lokaal stond in het venster 12:40 UTC); (3) de Jellyfin-log (sectie 28).

| Situatie | Bewijs | Resultaat |
|---|---|---|
| Toegelaten login (JEL-01) | events van pp-test-media, serverlog 12:37 UTC | `login` en direct daarna `authorize_application` (13:29:53/54, 13:32:46/47 en 13:37:14/15 lokaal). Serverlog: authorize 302, daarna `/application/o/token/` 200 en `/application/o/userinfo/` 200 |
| Geweigerde playtester (JEL-02) | events van pp-test-playtester, serverlog 12:40 UTC | enkel `login` (13:40:20 lokaal, client_id pp-jellyfin), geen `authorize_application`. Serverlog: authorize 200, geen token- of userinfo-aanvraag. Geen eigen weigeringsevent, ook geen policy- of suspicious-event |
| Mislukte login | events | `login_failed` voor gebruikersnaam pp-testmedia (13:36:35 en 13:36:43, bestaat niet, afgeleid: vergissing met de librarynaam) en voor akadmin (12:06:01) |
| Beheerwijzigingen | events van akadmin | model_created provider (toen nog pp-jellyfind) en application pp-jellyfin 12:12:32 (PUT `/api/v3/core/transactional/applications/`); model_updated application 12:13:19; model_updated provider 12:20:46 en 12:22:38 (PATCH `/api/v3/providers/oauth2/2/`); model_created policybinding 12:47:50 (POST `/api/v3/policies/bindings/`) |

**Beperkingen.**

1. De weigering is enkel indirect aantoonbaar: een login zonder `authorize_application`, en in de serverlog authorize 200 zonder token-aanvraag. Dat 200 de weigerpagina is, is afgeleid uit het verschil met de geslaagde login en uit wat ik in de browser zag (sectie 28).
2. De events van een beheerwijziging tonen model, methode en pad maar geen diff.
3. Wijzigingen in de Jellyfin-pluginconfiguratie en in Jellyfin zelf staan niet in Authentik.
4. Het Client IP is 172.18.0.1 (Docker-gateway), dus de bron van een login of beheerhandeling is niet herleidbaar.
5. Er bestaat een applicatie `pp-admin` (aangemaakt 14:28:57 lokaal) die niet in de repo staat; zie open-punten.md, punt 9.

## 30. Break-glassaccount voor Jellyfin (stap 023.4, 2026-12-10)

Machines: `media01` (10.20.27.172, prompt `bram@media01:~$`) en de pc `bramlaptop` (Chrome, incognitovenster). Eis: opdracht 6.8, een lokaal, gecontroleerd break-glassaccount blijft beschikbaar en wordt veilig gedocumenteerd zonder het wachtwoord. Beslissing: decisions-log #45. Beschrijving: `docs/access/break-glass.md`.

**Aanpak.** Het bestaande lokale account `pp-jf-admin` is het break-glassaccount, er is geen tweede account aangemaakt. Gecontroleerd in de Jellyfin-database via een kopie: `jellyfin.db` gekopieerd naar `/tmp/jfcheck` (map 700, enkel root), alleen-lezen opgevraagd met `python3` (het commando `sqlite3` bestaat niet op media01) en de kopie daarna verwijderd (`ls /tmp/jfcheck` gaf `No such file or directory`). Het wachtwoordveld zelf is niet geprint, enkel of er een wachtwoord is ingesteld.

| Controle | Machine | Resultaat |
|---|---|---|
| `sudo docker inspect jellyfin` (mounts) en `command -v python3 sqlite3` | media01 | config op `/var/lib/docker/volumes/media01_jellyfin-config/_data`, enkel `/usr/bin/python3` aanwezig |
| schema van `Users` en `Permissions` (alleen-lezen kopie) | media01 | `Users.AuthenticationProviderId` en `Permissions.Kind`, `Value`, `UserId` bestaan |
| gebruikers met provider, wachtwoord ingesteld en rechten | media01 | twee gebruikers. `pp-jf-admin`: provider `Jellyfin.Server.Implementations.Users.DefaultAuthenticationProvider` (lokaal), wachtwoord ingesteld, recht 0 = 1. `pp-test-media`: provider `Jellyfin.Plugin.SSO_Auth.Api.SSOController`, recht 0 = 0. `pp-test-playtester` bestaat niet in Jellyfin |
| login op `http://10.20.27.172:8096` met `pp-jf-admin`, nieuw incognitovenster | pc bramlaptop | het Controlepaneel is zichtbaar, dus het account heeft beheerrechten. Activiteit: `pp-jf-admin successfully authenticated`, 23:28, IP address 10.21.2.100 |
| `sudo docker logs jellyfin --since 10m`, gefilterd op `pp-jf-admin` | media01 | `Authentication request for pp-jf-admin has succeeded.` om 22:28:03 (UTC, gelijk aan 23:28 lokaal in het Activiteit-paneel) |
| `sudo docker logs authentik-server --since 10m`, geteld op `pp-jf-admin` | media01 | `0`: de login liep niet via Authentik |

**Beperkingen.**

1. Dit bewijst de lokale login, niet het gedrag tijdens een uitval van Authentik. Dat volgt in 026 (FAIL-01).
2. De login ging rechtstreeks naar poort 8096, niet via Traefik. Na 023.6 bereikt de pc die poort niet meer en moet de login opnieuw getest worden via `http://jellyfin.pixelpeak.test`.
3. Dat recht 0 de beheerder is, was een aanname uit het Jellyfin-model en is bevestigd door het zichtbare Controlepaneel, niet door documentatie.
4. `pp-test-media` heeft in de database ook een ingevuld wachtwoordveld ondanks de SSO-provider. Niet onderzocht (open-punten.md, punt 10).
5. Het lockoutgedrag bij mislukte pogingen is niet getest. `InvalidLoginAttemptCount` stond op 0.
6. Het wachtwoord is door mij bevestigd als labwachtwoord dat nergens anders wordt gebruikt (2026-12-10). Het staat niet in de repo.
7. `pp-jf-admin` is ook de dagelijkse beheerder van Jellyfin (beslissing #45).

## 31. Deactivatie en bestaande sessies in Jellyfin (stap 023.5, 2026-12-10)

Machines: `media01` (10.20.27.172, prompt `bram@media01:~$`) en de pc `bramlaptop` (Chrome). Eis: opdracht 6.8, deactivatie met een nieuwe en een bestaande sessie onderzocht. Vervolg op sectie 23 (Authentik-sessies). Tijden: Jellyfin-log en Jellyfin-database staan in UTC, Authentik-events in lokale tijd (UTC plus 1 uur).

**Opzet.** `pp-test-media` was via SSO ingelogd in Jellyfin in een incognitovenster (venster A, login 22:40:17 UTC, de video speelde). Daarna deactiveerde `akadmin` het account in Authentik (23:45:43 lokaal) en probeerde `pp-test-media` opnieuw in te loggen in een tweede incognitovenster (venster B).

| Moment | Bron | Resultaat |
|---|---|---|
| voor deactivatie | Authentik (psql, 22:40:50 UTC) | `pp-test-media` actief, 5 sessies |
| voor deactivatie | Jellyfin-log | SSO-login geslaagd om 22:40:17, afspeelbeleid om 22:40:22 (UTC) |
| voor deactivatie | Jellyfin, tabel `Devices` (alleen-lezen kopie) | 4 aanmeldingen: `pp-test-media` 12:37 en 22:40, `pp-jf-admin` 12:37 en 22:28 (UTC) |
| deactivatie | Authentik-event | `model_updated` door `akadmin`, PATCH `/api/v3/core/users/9/`, 23:45:43 lokaal |
| erna, venster A | mijn waarneming | de video bleef spelen |
| erna, venster B | ik en Authentik-event | inloggen lukte niet, `login_failed` voor `pp-test-media` om 23:46:31 lokaal |
| erna | Authentik (psql) | `is_active` f en 0 sessies |
| erna | Jellyfin, tabel `Devices` | de rijen van `pp-test-media` bestaan nog, laatste activiteit van de sessie van 22:40 is 22:46:28 UTC (23:46:28 lokaal), dus na de deactivatie |

**Conclusie.** Een nieuwe login wordt in Authentik geweigerd en de Authentik-sessies verdwijnen, maar een lopende Jellyfin-sessie blijft werken omdat Jellyfin een eigen aanmelding bijhoudt (tabel `Devices`) die Authentik niet kent. Bij offboarding moet naast het deactiveren in Authentik ook de Jellyfin-aanmelding van die gebruiker ingetrokken worden.

**Beperkingen.**

1. Het intrekken via het Jellyfin-Dashboard is niet getest: venster A was de volgende dag al gesloten en ik ga ervan uit dat het werkt. Het menu-item Apparaten bestaat (zichtbaar op de screenshot van het Controlepaneel), het intrekken zelf en de exacte knop zijn niet gezien.
2. Hoe lang een Jellyfin-aanmelding zonder activiteit geldig blijft, is niet bekeken. De oude rijen van 12:37 UTC bestaan nog; of die tokens nog geldig zijn, is niet getest.
3. Dat de video bleef spelen is een waarneming van mij, geen logregel.
4. Het weghalen van een groep tijdens een lopende sessie is niet getest.
5. De kolom `IsActive` in `Devices` stond overal op 0 en de betekenis is onbekend; ze is niet als bewijs gebruikt.
6. Of `pp-test-media` in Authentik daarna is geheractiveerd, staat niet vast.

## 32. Backendisolatie van Jellyfin (poort 8096) en hertest van de logins (stap 023.6, 2026-12-11)

Machines: `media01` (10.20.27.172), `edge01` (10.20.27.171) en de pc `bramlaptop` (10.21.2.100, PowerShell en Chrome). Techniek: het recept uit sectie 12 met poort 8096, geen nieuwe beslissing in de decisions-log. De poortpublicatie in `media01/compose.yml` is niet gewijzigd (8096 staat enkel op 10.20.27.172), alleen het commentaar.

Uitgevoerd op media01 (prompt `bram@media01:~$`):

    sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 8096 --ctdir ORIGINAL -j DROP
    sudo iptables -I DOCKER-USER -s 10.20.27.171 -p tcp -m conntrack --ctorigdstport 8096 -j RETURN
    sudo netfilter-persistent save

Resultaat in `sudo iptables -S DOCKER-USER`: eerst de RETURN en de DROP voor 8096, daarna die voor 9000, 8083 en 8081.

Bewijs (2026-12-11):

| Controle | Machine | Resultaat |
|---|---|---|
| `curl.exe -sI --max-time 3 http://10.20.27.172:8096/` (voor-meting, vooraf) | pc bramlaptop | `HTTP/1.1 302 Found`, exitcode 0 |
| `sudo iptables -S DOCKER-USER` na het toevoegen | media01 | RETURN voor 10.20.27.171 en DROP met `--ctdir ORIGINAL` voor 8096, boven de regels van 9000, 8083 en 8081 |
| `curl -sI --max-time 3 http://10.20.27.172:8096/ \| head -1` | edge01 | `HTTP/1.1 302 Found` |
| `curl -sI --max-time 5 -H "Host: jellyfin.pixelpeak.test" http://127.0.0.1/ \| head -1` (Traefik) | edge01 | `HTTP/1.1 302 Found` |
| `curl.exe -sI --max-time 3 http://10.20.27.172:8096/` (PRX-02) | pc bramlaptop | geen antwoord, exitcode 28 |
| Na `sudo reboot`: `sudo iptables -S DOCKER-USER \| grep 8096` | media01 | RETURN en DROP staan er nog |
| Na herstart: `sudo docker compose ps` | media01 | alle zes de containers Up, de vijf met healthcheck (healthy) na ongeveer een minuut |
| Na herstart: dezelfde twee curl-tests | edge01 | twee keer 302 |
| Na herstart: dezelfde curl-test | pc bramlaptop | geen antwoord, exitcode 28 |
| `select username, is_active from authentik_core_user ...` voor `pp-test-media` | media01 (docker exec authentik-db psql) | voor: `f`, na heractivatie in Authentik (Directory > Users): `t` |
| Break-glass: lokale login `pp-jf-admin` op `http://jellyfin.pixelpeak.test` (incognitovenster) | pc bramlaptop | Controlepaneel zichtbaar. Jellyfin-log (UTC): `11:24:33 ... Authentication request for pp-jf-admin has succeeded.` Activiteit: `pp-jf-admin successfully authenticated`, 12:24 lokaal, `IP address: 10.20.27.171` |
| SSO-login `pp-test-media` via `http://jellyfin.pixelpeak.test/sso/OID/start/authentik` (nieuw incognitovenster) | pc bramlaptop | eigen waarneming: login slaagt, enkel library `pp-testmedia`, afspelen werkt |

**Conclusie.** PRX-02 is bewezen: de pc krijgt een timeout op 8096, edge01 en Traefik werken, ook na een herstart van media01. De break-glasslogin en de SSO-login werken na de afscherming via `jellyfin.pixelpeak.test`. Stap 023 is hiermee afgerond.

**Beperkingen.**

1. Bronadres via Traefik: Jellyfin toont 10.20.27.171 (edge01), terwijl rechtstreekse logins eerder die dag 10.21.2.100 (de pc) toonden. Jellyfin ziet enkel de proxy; de instelling voor bekende proxies is later gezet (sectie 46). De herleidbaarheid van logins in de Jellyfin-audit is daardoor beperkt (procesdossier.md 2.5).
2. De SSO-hertest is een waarneming van mij; er is geen screenshot of logregel van bewaard en de Authentik-events zijn niet bekeken.
3. Het Tailscale-pad naar 8096 is niet apart getest. Afgeleid uit sectie 24 en 27: Jellyfin luistert enkel op 10.20.27.172, niet op het Tailscale-adres.
4. Meldingen in het Jellyfin-Controlepaneel: `User pp-test-media has been deleted` (2026-12-10 om 13:36), terwijl `pp-test-media` op 2026-12-10 om 23:47 weer online kwam. Afgeleid, niet onderzocht: de SSO-login maakte de gebruiker opnieuw aan.
5. Niet getest: het lockoutgedrag van de break-glasslogin en de login tijdens een Authentik-uitval (026).

## 33. Adminapp achter Traefik forward auth met pp-it-admins (stap 024.2, 2026-12-11)

Machines: `media01` (10.20.27.172, Authentik en adminapp), `edge01` (10.20.27.171, Traefik) en de pc `bramlaptop` (Chrome, incognitovenster). Keuze: decisions-log #46.

**Wijzigingen**
- Authentik, applicatie `pp-admin` (provider proxy, mode forward_single, external_host http://admin.pixelpeak.test): gebonden aan groep `pp-it-admins` (order 0, negate uit, enabled aan). Controle: een rij `pp-it-admins | 0 | f | t`.
- Authentik, ingebouwde outpost `authentik Embedded Outpost`: bedient `pp-admin`. Veld `authentik_host` gezet op `https://auth.pixelpeak.test` (was `http://localhost:9000`), zie fouten 1 en 2.
- Traefik `edge01/traefik/dynamic.yml` (repo en live identiek, sha256 97911c13839a48696e0f40259be4e4cbbc31cfc1ebbd8915198331db90e910fd): router `admin-outpost` (Host admin.pixelpeak.test en pad /outpost.goauthentik.io/, priority 100, naar auth-svc), router `admin` (Host admin.pixelpeak.test, middleware admin-auth, naar admin-svc), middleware `admin-auth` (forwardAuth naar http://10.20.27.172:9000/outpost.goauthentik.io/auth/traefik, zeven X-authentik-headers worden doorgegeven), service `admin-svc` (http://10.20.27.172:8083).

**Uitgevoerd**

Op edge01 (reservekopie van het live bestand naar /home/bram/dynamic.yml.voor-admin):

    sudo cp -p /etc/traefik/dynamic/dynamic.yml /home/bram/dynamic.yml.voor-admin
    sudo cp /home/bram/dynamic.yml.nieuw /etc/traefik/dynamic/dynamic.yml

Op media01 (authentik_host in de outpostconfig, daarna herstart van authentik-server):

    sudo docker exec authentik-db psql -U authentik -d authentik -c "update authentik_outposts_outpost set _config = jsonb_set(_config::jsonb, '{authentik_host}', '\"https://auth.pixelpeak.test\"') where name = 'authentik Embedded Outpost';"
    sudo docker compose restart authentik-server

**Bewijs (2026-12-11)**

| Controle | Machine | Resultaat |
|---|---|---|
| Na deploy, zonder login, vóór de outpostfix | edge01 | 302 naar http://localhost:9000 |
| Na de outpostfix, zonder login | edge01 | 302, Location https://auth.pixelpeak.test/application/o/authorize/ |
| `join.pixelpeak.test` (regressie) | edge01 | 200 OK |
| Positief: pp-test-itadmin (lid van pp-it-admins) | pc, incognito | adminapp toont X-Authentik-Groups pp-it-admins, Meta-App en Meta-Provider pp-admin; adminapp-log: 10.20.27.171 user=pp-test-itadmin 200; events: login en authorize_application (pp-admin) om 13:04:52 |
| Negatief: pp-test-media (enkel pp-media-users) | pc, incognito | auth.pixelpeak.test toont "Toestemming geweigerd, Verzoek is geweigerd."; adminapp krijgt geen verzoek; events: login om 14:25:04 en 14:25:55, geen authorize_application |

**Fouten onderweg**
1. Redirect naar localhost:9000. Eerste poging: `authentik_host_browser` op https://auth.pixelpeak.test gezet. Dat veranderde de redirect niet, ook niet na herstart. De instelling staat er nog, maar lost dit niet op.
2. Het interfaceveld `authentik_host` (Configuration YAML) sloeg de wijziging niet op: na Update bleef de databasewaarde http://localhost:9000. Oorzaak niet onderzocht. Daarom de directe UPDATE hierboven. Die wijziging staat niet als auditevent in Authentik.
3. Login van pp-test-media om 14:24:59 gaf login_failed. Oorzaak niet onderzocht (waarschijnlijk een verkeerd wachtwoord bij de eerste poging, niet bevestigd).

**Beperkingen**
- TOTP ontbreekt (024.3). IAM-01 en IAM-02 zijn daarom niet volledig: het groepsdeel is bewezen.
- Header-spoofing (024.4) en fail-closed (024.5) zijn niet getest. De adminapp neemt X-Authentik-headers nog blind over (sectie 26), maar poort 8083 is enkel bereikbaar vanaf edge01 (DOCKER-USER).
- Het Tailscale-pad naar admin.pixelpeak.test is niet apart getest.
- Het bronadres in de adminapp-log is edge01 (10.20.27.171), net als bij Jellyfin via Traefik (procesdossier.md 2.5).
- authentik_host is via SQL gezet. Controleer in de interface of de waarde klopt (Applications > Outposts > authentik Embedded Outpost).

## 34. TOTP als step-up MFA voor de adminapp (stap 024.3, 2026-12-20)

Machines: de pc `bramlaptop` (Chrome: gewoon venster als `pp-test-itadmin`, incognitovenster als `akadmin`) en `media01` (10.20.27.172, database en logs). In deze stap is niets in Traefik, Compose of de outpost gewijzigd en niets nieuws in Authentik aangemaakt, behalve het TOTP-apparaat.

**Vooraf vastgesteld**
- Klok: UTC-tijd pc 10:06:00, media01 10:06:01 (binnen de SSH-vertraging); media01 meldt `System clock synchronized: yes` en `NTP service: active`.
- De Authorization Flow van de provider `pp-admin` is `pp-admin-authorization` (titel PixelPeak Admin Authorization) met een stage: `pp-admin-mfa` (Authenticator Validation Stage, order 10). Flow en stage bestonden al. Gelezen in de interface: Device Classes enkel TOTP Authenticators, Last validation threshold `seconds=0`, Not configured action Deny the user access. De WebAuthn-instellingen gelden niet (WebAuthn staat uit), Throttling settings zijn niet bekeken.

**Uitgevoerd**

Op de pc, als `pp-test-itadmin`: Settings > Credentials > MFA-apparaten > Inschrijven, type TOTP. Het apparaat heet `TOTP Authenticator` (type TOTP Device), aangemaakt om 11:14:53. De seed staat enkel in de authenticator-app van mij, nooit in de repo.

**Bewijs (lokale tijd, tabel `authentik_events_event` op media01, gebruiker `pp-test-itadmin`)**

| Tijd | Event | Betekenis |
|---|---|---|
| 11:27:37 | login_failed, stage pp-admin-mfa | foute code 1 |
| 11:27:52 | login_failed, stage pp-admin-mfa | foute code 2 |
| 11:28:16 | authorize_application (pp-admin) | juiste code, toegang |

Foutmelding in de browser: Invalid Token. Please ensure the time on your device is accurate and try again. Na de juiste code toonde de adminapp (screenshot): Forward auth gaf toegang voor pp-test-itadmin, X-Authentik-Groups pp-it-admins, X-Authentik-Meta-App en -Provider pp-admin.

**Beperkingen**
- In de events staan twee foute pogingen (11:27).
- De TOTP-vraag komt bij het autoriseren van `pp-admin`; de eerdere login van 11:08:38 was enkel wachtwoord (default-authentication-flow). Afgeleid uit de events.
- Bij elke poging staat ook een model_updated op het TOTP-apparaat (pk 1). Niet onderzocht.
- Adminapp-log: `docker logs adminapp --since 30m | grep -v healthz` gaf om ongeveer 11:33 niets, terwijl de pagina getoond werd; een eerder `--since 60m` gaf ook niets. Onverklaard, dus geen adminapp-logbewijs voor deze test.
- Not configured action Deny is gelezen maar niet getest (geen gebruiker zonder TOTP-apparaat geprobeerd).
- IAM-01: het groepsdeel is bewezen in sectie 33, het TOTP-deel hier. De volledige testmatrix volgt in 027.

## 35. Header-spoofingtest op de adminapp (stap 024.4, IAM-02, 2026-12-22)

Machines: de pc `bramlaptop`, `edge01` (10.20.27.171, Traefik) en `media01` (10.20.27.172, adminapp). Er is niets aan de configuratie gewijzigd.

| Test | Actie vanaf de pc | Resultaat |
|---|---|---|
| Zonder login | curl.exe naar 10.20.27.171 met Host admin.pixelpeak.test, X-Authentik-Username akadmin en X-Authentik-Groups pp-it-admins | 302 naar https://auth.pixelpeak.test/application/o/authorize/, geen toegang |
| Traefik omzeilen | dezelfde headers rechtstreeks naar 10.20.27.172:8083 | geen antwoord, exitcode 28 |
| Met geldige login (pp-test-itadmin, incognito) | fetch in de Chrome-console met X-Authentik-Username akadmin en X-Authentik-Groups nep-groep | adminapp ontving pp-test-itadmin en pp-it-admins |

Conclusie: de zelf aangeleverde waarden omzeilen de login niet en komen niet bij de adminapp aan. De backend gaf vanaf de pc rechtstreeks geen antwoord.

**Beperkingen**
- Enkel de headers voor gebruikersnaam en groepen zijn vervalst. De andere headers zijn niet getest, ook geen X-Authentik-headers die niet in authResponseHeaders staan.
- `sudo docker logs adminapp --since 30m 2>&1 | grep -v healthz` op media01 gaf niets, dus geen logbewijs. Oorzaak onbekend.

## 36. Fail-closed test van de adminapp bij uitval van Authentik (stap 024.5, 2026-12-22)

Machines: `media01` (10.20.27.172, Authentik en adminapp), `edge01` (10.20.27.171, Traefik) en de pc `bramlaptop`. Er is niets aan de configuratie gewijzigd.

| Stap | Actie | Resultaat |
|---|---|---|
| Uitval | media01: `sudo docker compose stop authentik-server` | authentik-server Exited (0), adminapp Up (healthy) |
| Bestaande sessie | Chrome incognito, pp-test-itadmin, http://admin.pixelpeak.test opnieuw geladen | HTTP ERROR 500, geen adminpagina |
| Nieuw verzoek | curl.exe naar 10.20.27.171 met Host admin.pixelpeak.test, X-Authentik-Username akadmin en X-Authentik-Groups pp-it-admins | 500 |
| Herstel | media01: `sudo docker compose start authentik-server` | authentik-server Up (healthy) |
| Na herstel | hetzelfde incognitovenster | adminapp toont pp-test-itadmin en pp-it-admins, zonder nieuwe login |

Conclusie: zonder Authentik en outpost laat Traefik niemand door naar de adminapp.

**Beperkingen**
- De embedded outpost draait in authentik-server, dus Authentik en outpost zijn samen uitgevallen. Uitval van enkel de database of de worker is niet getest.
- Enkel de adminapp is hier getest. Jellyfin en de wereldkaart volgen in 025 en 026.
- Het Tailscale-pad naar admin.pixelpeak.test is niet getest.


## 37. Forward auth op de wereldkaart (stap 025.1, 2026-12-22)

Machines: `media01` (10.20.27.172, Authentik) en `edge01` (10.20.27.171, Traefik). Keuze: decisions-log #48.

- Vooraf op edge01: kaart rechtstreeks en via Traefik 200.
- Authentik: provider en applicatie `pp-map`, binding `pp-map-viewers` (order 0), toegevoegd aan de embedded outpost; `authentik_host` daarna nog https://auth.pixelpeak.test.
- Traefik: router `map-outpost` toegevoegd, router `map` kreeg middleware `admin-auth`. Reservekopie op edge01: /home/bram/dynamic.yml.voor-map.
- Na deploy zonder login: map 302 naar https://auth.pixelpeak.test, join 200, admin 302.


## 38. Toegang tot de wereldkaart per groep (stap 025.2, 2026-12-22)

Op de pc bramlaptop, Chrome incognito, http://map.pixelpeak.test.

- MAP-01: `pp-test-map` (pp-map-viewers) ziet de kaart, zonder TOTP.
- MAP-02: `pp-test-playtester` (pp-playtesters) krijgt Toestemming geweigerd en ziet geen kaart.
- `pp-media-users` en `pp-pending-players` zijn niet apart getest; de applicatie heeft enkel de binding aan `pp-map-viewers`.


## 39. Header-spoofingtest op de wereldkaart (stap 025.3, MAP-03, 2026-12-22)

Vanaf de pc bramlaptop, curl.exe met X-authentik-username akadmin en X-authentik-groups pp-map-viewers, zonder login.

- Via Traefik (10.20.27.171, Host map.pixelpeak.test): 302, geen toegang.
- Rechtstreeks naar 10.20.27.173:8082: 000, exitcode 28.
- De kaart is statisch (nginx) en doet niets met identity-headers. Een test met valse headers binnen een geldige sessie is daarom niet gedaan.


## 40. Fail-closed test van de wereldkaart (stap 025.4, 2026-12-22)

Op media01 (10.20.27.172) authentik-server gestopt (de embedded outpost draait daarin) en daarna weer gestart.

- Tijdens de uitval, map.pixelpeak.test via Traefik met valse X-authentik-headers: 500, geen kaart.
- Na de start: authentik-server healthy en de kaart weer zichtbaar (mijn waarneming).
- Niet vastgelegd: wat een al aangemelde browsersessie tijdens de uitval toonde. Uitval van enkel de database of de worker is niet getest.


## 41. Fail-closed test bij uitval van Authentik (stap 026, FAIL-01, 2026-12-22)

Machines: `media01` (10.20.27.172), Traefik op `edge01` (10.20.27.171) en de pc `bramlaptop`. Uitval: `sudo docker compose stop authentik-server` (de embedded outpost draait daarin). Er is niets aan de configuratie gewijzigd.

| Test | Tijdens de uitval | Na herstart |
|---|---|---|
| Nieuwe Jellyfin-SSO-login (`/sso/OID/start/authentik`, nieuw incognitovenster) | `Error processing request.`, geen inlogscherm, geen bibliotheek | `pp-test-media` ziet `pp-testmedia` |
| `admin.pixelpeak.test` (curl zonder sessie, Host-header naar edge01) | 500 | `pp-test-itadmin` ziet de adminapp met `pp-it-admins` |
| `map.pixelpeak.test` (idem) | 500 | `pp-test-map` ziet de kaart |
| `join.pixelpeak.test` (idem) | 200 | niet opnieuw getest |

**Break-glass.** In een aparte uitval (authentik-server gestopt om 11:58:51 UTC, 12:58:51 lokaal, en pas na de controle weer gestart) slaagde de lokale login van `pp-jf-admin` via `http://jellyfin.pixelpeak.test` en was het Controlepaneel zichtbaar. Jellyfin, Activiteit: `pp-jf-admin successfully authenticated`, 12:59, IP 10.20.27.171 (edge01).

**Beperkingen**
- De gefilterde `docker logs jellyfin` op `pp-jf-admin` gaf geen regel, ook niet met `--since 30m`, hoewel Activiteit een login toonde. Oorzaak niet onderzocht.
- Bestaande sessies tijdens de uitval zijn in deze test niet bekeken (adminapp: zie sectie 36).
- Uitval van enkel de database of de worker is niet getest. Het Tailscale-pad is niet getest.

## 42. VPN-01 en VPN-04 via Tailscale (stap 027.2, 2026-12-22)

Pc bramlaptop, PowerShell en Chrome incognito. Er is niets aan de configuratie gewijzigd.

- VPN-01, profiel 3eeb (beheerder@example.com): jellyfin.pixelpeak.test wijst naar 100.123.3.121, route via de adapter Tailscale, curl 302. SSO-login pp-test-media, video speelt. Authentik-events (lokale tijd): 13:10:31 login, 13:10:32 authorize_application (pp-jellyfin).
- VPN-04, profiel 2270 (BramDeBevere@github): zelfde naam en route via Tailscale, curl 302. pp-test-playtester krijgt Toestemming geweigerd (gezien op screenshot). Test-NetConnection 100.123.3.121 -Port 22 geeft False.
- VPN-04, SSH: naar 10.20.27.171 (labpad), met PubkeyAuthentication=no en met gebruiker onbekend: beide Permission denied (publickey).

## 43. IAM-05: pending-account tegen alle beschermde diensten (stap 027.2, 2026-12-22)

Pc bramlaptop, Chrome incognito. Account pp-test-pending: actief, enkel pp-pending-players (door mij gecontroleerd). Enige wijziging: ik stelde een wachtwoord in.

- Jellyfin-SSO, map.pixelpeak.test en admin.pixelpeak.test: toegang geweigerd (mijn waarneming).
- https://auth.pixelpeak.test/if/admin/: komt op /if/user/ met Geen beschikbare toepassingen, geen beheer (screenshot).
- Niet getest met dit account: Minecraft. Het heeft geen Tailscale-identiteit en staat niet op de whitelist (zie VPN-03, sectie 13).

## 44. SEC-02: beheerinterfaces als Staff en playtester (stap 027.2, 2026-12-22)

Pc bramlaptop, PowerShell en Chrome. Er is niets aan de configuratie gewijzigd.

- Profielen 3eeb en 2270: 100.123.3.121, 100.95.153.67 en 100.68.78.106 poort 22 via Tailscale: False.
- Proxmox 10.20.27.8:8006 met NetBird aan (route wt0): True. Dat is de beheerderstoegang van de pc en telt niet als Staff-test.
- Na netbird down (profiel 2270, route Wi-Fi): 8006 False. Daarna netbird up.
- admin.pixelpeak.test als pp-test-playtester: Toestemming geweigerd (screenshot).

Correctie op sectie 14: SEC-01 is daar niet bewezen. Er is niet met een Guest-client getest (issue T-01).

## 45. SEC-01: SSH beperken tot de beheerpc (2026-12-27)

Op edge01, media01 en game01, met een tijdelijk vangnet via systemd-run:

    sudo iptables -I INPUT -i ens18 -p tcp --dport 22 ! -s 10.21.2.100 -j DROP
    sudo ip6tables -I INPUT -i ens18 -p tcp --dport 22 -j DROP
    sudo netfilter-persistent save

iptables-persistent is op edge01 hiervoor geinstalleerd.

Resultaat: SSH vanaf de beheerpc werkt, vanaf een andere VM exitcode 124. Traefik gaf daarna nog 200 voor join.pixelpeak.test. Vanaf edge01 zijn Proxmox 8006 en 22 wel bereikbaar (exitcode 0).

Niet getest: het gedrag na een herstart en de IPv6-regel. Niet bevestigd: of andere gebruikers van de labtunnel ook als 10.21.2.100 binnenkomen.

Herstel als de beheerpc een ander adres krijgt: via de Proxmox-console op de VM `sudo iptables -D INPUT -i ens18 -p tcp --dport 22 ! -s 10.21.2.100 -j DROP`.

## 46. Jellyfin: bekende proxy, sessie bij uitval en uitloggen (2027-01-01)

Machines: `media01` (10.20.27.172) en de pc `bramlaptop` via Tailscale.

**Bekende proxy.** In Jellyfin onder Controlepaneel > Netwerken staat bij Bekende proxy's `10.20.27.171` (edge01). Daarna `sudo docker restart jellyfin`. Controle: `network.xml` bevat dat adres onder `KnownProxies`. Een nieuwe login van `pp-jf-admin` om 11:53 toont in Activiteit het Tailscale-adres van de pc (100.110.149.x) in plaats van edge01. Op 2026-12-11 stond daar nog 10.20.27.171 (sectie 32). Het labpad is niet opnieuw getest.

**Bestaande sessie bij uitval.** `pp-test-media` ingelogd via SSO met de video. Daarna `sudo docker compose stop authentik-server`. Ook na het herladen van de pagina bleef de video werken. Daarna `sudo docker compose start authentik-server`. Jellyfin houdt dus een eigen sessie bij die niet van Authentik afhangt.

**Uitloggen.** Afgemeld in Jellyfin en in hetzelfde venster opnieuw `/sso/OID/start/authentik` geopend: meteen binnen zonder wachtwoord. Uitloggen in Jellyfin beeindigt de sessie in Authentik dus niet. Wie echt wil uitloggen moet ook in Authentik uitloggen (niet getest).
