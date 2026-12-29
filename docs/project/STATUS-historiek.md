# STATUS: historiek tot en met 29 december 2026

> Dit is het oude, volledige STATUS-bestand, bewaard als procesbewijs. Sommige zinnen beschrijven een
> tussenstand die intussen achterhaald is. De actuele stand staat in [STATUS.md](STATUS.md).

Laatst bijgewerkt: 2026-12-29. Stand: 27 tests PASS, 1 FAIL (SEC-01). Deadline: 3 januari 2027.
Volledige historiek: onderaan dit bestand.

Dit bestand is de actuele waarheid. Bij twijfel: dit bestand en de rest van de repo kloppen, niet een aanname.

## Wat werkt en getest is

- **Proxmox / VM's**: edge01 (100), media01 (101), game01 (102) draaien, binnen resourcebudget. Zie `proxmox/vm-inventory.md`.
- **SSH**: sleutel-only op alle drie, negatieve test (`PubkeyAuthentication=no` → `Permission denied`) geslaagd op alle drie. → MGT-01 gedeeltelijk gedekt, SSH-deel van VPN-04 gedekt.
- **Docker**: Engine + Compose v2 op alle drie, reproduceerbaar via officiële apt-repo.
- **Tailscale**: alle drie VM's in het projecttailnet, juiste tags bevestigd (`tag:edge`/`tag:media`/`tag:game`), poortinventarissen voor/na gemaakt. ACL-policy met groepen/grants/tests **opgeslagen en de tests slagen** (bevestigd door student in Tailscale-console, 2026-12-04). Beide identiteiten (Google + GitHub) goedgekeurd als gebruiker.
- **Split DNS**: dnsmasq-lab + dnsmasq-ts op edge01 draaien, Tailscale Split DNS voor `pixelpeak.test` → `100.123.3.121` geconfigureerd. Getest met `dig`, ook getest vanaf een echte, losse tailnetclient (pc `bramlaptop`, Google-identiteit, 2026-12-06): DNS-01 geslaagd. Het lab-pad (10.20.27.171) is alleen vanaf edge01 zelf getest.
- **Traefik**: draait op edge01 (static + dynamic config gescheiden, file-provider, dashboard uit). Eén route werkend: `join.pixelpeak.test` → `http://10.20.27.172:8081` (join-page op media01), getest met Host-header curl: **200 OK**. Herbevestigd op 2026-12-06 (WEB-01): vanaf de pc bramlaptop, via echte DNS-lookup en Traefik, 200 OK.
- **Minecraft-server (game01)**: draait (itzg/minecraft-server:2026.9.2, vanilla 26.1.2, Java 25), limieten en whitelist actief, wereld overleeft herstart, `game.pixelpeak.test` via Split DNS. Getest op 2026-12-07: labpad, VPN-02, VPN-03, MC-01 (join met gelicentieerde client, spelersnaam Bram383383) en RCON dicht vanaf de pc. Bewijs: `docs/operations/installation-runbook.md` sectie 13. Poort 25565 staat bewust op alle interfaces (decisions-log #22). Extra testnode `bramlaptop-1` (GitHub-identiteit) in het tailnet laten staan.
- **Wereldkaart (stap 017)**: eenmalig Python-script (game01/world-map/generate_map.py) genereert een statische PNG van de effectief verkende zone (WORLD_SURFACE-heightmap, 137 chunks, 192x192 px, 24 KB). Webcontainer nginx:1.27-alpine (256 MB limiet) enkel op het labadres van game01 (10.20.27.173:8082). Traefik-route map.pixelpeak.test toegevoegd (200 OK, labpad), join.pixelpeak.test regressiegetest (200 OK). Nog zonder forward auth (stap 025). Backendisolatie: zie de bullet hieronder (stap 018).
- **Backendisolatie wereldkaart (stap 018)**: DOCKER-USER-regels op game01 voor poort 8082 (RETURN voor edge01 10.20.27.171, DROP met --ctdir ORIGINAL voor de rest), opgeslagen met netfilter-persistent (iptables-persistent is nu aanwezig op game01). Getest op 2026-12-08, ook na herstart van game01: edge01 200 OK, pc timeout (exitcode 28), map.pixelpeak.test 200 OK via Traefik, Minecraft 25565 onaangetast. MAP-03 netwerkdeel gedekt, de header-spoofingtest volgt in stap 025. Bewijs: docs/operations/installation-runbook.md sectie 15, beslissing #29.
- **Poortcontrole game01 (stap 016)**: volledige poortinventaris (baseline -> docker -> tailscale -> minecraft) nagelopen, elke nieuwe poort verklaard, geen onverwachte poorten. RCON (25575) bevestigd dicht op drie manieren (server zelf, labpad vanaf edge01, labpad vanaf de pc). SEC-01/SEC-02 getest: enkel 22 (sleutel-only) en 25565 (bewust, #22/#26) bereikbaar via het labpad, verder niets. Bewijs: docs/operations/installation-runbook.md sectie 14.
- **Reverse-proxydocument**: `docs/access/reverse-proxy.md` bestaat (commit 0f5fb7b, 2026-12-07). De live config op edge01 is gecontroleerd en identiek aan `edge01/traefik/` in de repo. Nog niet gedaan in Traefik (staat eerlijk in sectie 6 van dat document): security headers, TLS op websecure, forward auth.
- **Uitnodigingspagina**: gebouwd op media01 (nginx-container, aangepaste versie van de meegeleverde `index.html`, met deelnamevoorwaarden + duidelijke CTA toegevoegd). Inhoud voldoet aan eis 6.7 (geen formulierbackend/wachtwoorden/tokens/persoonsgegevens/database).
- **Backendisolatie media01:8081 (WEB-02)**: opgelost en getest op 2026-12-06, ook na herstart van media01. Alleen edge01 (10.20.27.171) bereikt poort 8081 (200 OK), de pc krijgt een timeout. Recept en bewijs: `docs/operations/installation-runbook.md` sectie 12, oorzaak in decisions-log #20.
- **Authentik + PostgreSQL (stap 019, afgerond 2026-12-09)**: media01/compose.yml bevat nu postgresql (postgres:16-alpine, enkel netwerk media01-db, geen ports), authentik-server en authentik-worker (ghcr.io/goauthentik/server:2026.8.5, netwerken authentik + db; enkel de server publiceert 127.0.0.1:9000) en de named volumes authentik-db en authentik-data. Het bestand is op media01 gekopieerd (2916 bytes, identiek aan de repo). Op media01 staat ~/media01/.env met AUTHENTIK_SECRET_KEY (64 tekens) en POSTGRES_PASSWORD (48 tekens), rechten 600, buiten Git, zelf gegenereerd en nooit in een chat getoond. `sudo docker compose config --quiet` gaf CONFIG_OK. Stack gestart op 2026-12-08: alle drie de Authentik-containers (healthy) na de eerste migraties (de worker gaf tijdens de migraties tijdelijk fouten, zie beslissing #31), media01-db is internal en bevat enkel de drie Authentik-containers, op de host staat enkel 127.0.0.1:9000 (tijdelijk, voor de beheerder via een SSH-tunnel), geen 5432 of 9443, labadres :9000 geeft geen verbinding (getest vanaf edge01 en de pc). Beheerder akadmin is aangemaakt (wachtwoord enkel bij de student). Limieten: server 1024m/1.0 cpu, worker 768m/0.5, database 384m/0.5, join-page 64m/0.25. Regressie na herstart: join-page 8081 200 vanaf edge01, timeout vanaf de pc, join.pixelpeak.test 200. De basis-URL van Authentik staat op http://localhost:9000 en moet veranderen zodra Authentik via Traefik bereikbaar wordt (stap 024/025). Beslissing #32. Beslissingen #30 en #31. Bewijs: runbook sectie 16.

- **Authentik-groepen (stap 020.1, 2026-12-09):** de vijf groepen pp-pending-players, pp-playtesters, pp-map-viewers, pp-media-users en pp-it-admins bestaan, aangemaakt in de Authentik-webinterface (Map > Groepen), zonder supergebruiker-privileges en zonder bovenliggende groep, alle met 0 leden. Bevestigd in de interface (8 groepen) en in de database: enkel authentik Admins heeft is_superuser = t. De interface van Authentik stond toen in het Nederlands (deels Engels in het menu) en staat sinds 2026-12-09 in het Engels. Bewijs: runbook sectie 17.

- **Authentik-testidentiteiten (stap 020.2, 2026-12-09):** vijf gebruikers van het type Internal User bestaan in Authentik: pp-test-pending (groep pp-pending-players), pp-test-playtester (pp-playtesters), pp-test-media (pp-media-users), pp-test-map (pp-map-viewers) en pp-test-itadmin (pp-it-admins), elk in precies een groep en nog zonder wachtwoord. Aangemaakt in de webinterface onder Directory > Users; de groep is achteraf toegevoegd via de gebruiker zelf, want het aanmaakformulier heeft geen groepenveld. Bevestigd in de database: 5 rijen in de koppeltabel authentik_core_user_groups, elke gebruiker een groep, en enkel authentik Admins heeft is_superuser = t. Bewijs: runbook sectie 18. Beslissing #33.

- **pp-playtesters zonder toegang (stap 020.5, voorlopig bewijs, 2026-12-09):** in Authentik bestaan 0 applicaties (database en Applications > Applications: No objects found.) en 0 bindings aan een groep of gebruiker (12 bindings enkel aan een policy, niet onderzocht). Zonder applicatie kan geen groep, ook pp-playtesters niet, toegang geven. De echte weigering volgt in 023.2 (JEL-02) en 025.2 (MAP-02). Beslissing #36, runbook sectie 20. Nieuw: docs/access/identity-access-matrix.md en docs/access/enrollment-lifecycle.md (stap 020 afgerond).

- **Auditevents lifecycle (stap 021.1, 2026-12-09):** de echte events zijn opgezocht en genoteerd in docs/access/enrollment-lifecycle.md (sectie Echte auditevents) en runbook sectie 21. Activeren en deactiveren zijn Model updated, model user, PATCH op /api/v3/core/users/<id>/ (zonder diff in het event). Een groep toekennen is Model updated, model group, POST .../add_user/. Gelukte en mislukte logins zijn Login en Failed login. Staat nu: nietmijnpp01 is inactief en zit in pp-media-users en pp-pending-players (opgeruimd in 021.2, zie de bullet Offboarding hieronder). Beslist in 021.2: ja, pp-pending-players verdwijnt bij goedkeuren (beslissing #37).

- **Offboarding (stap 021.2, 2026-12-10):** de drie lagen zijn apart ingetrokken en daarna hersteld. Authentik: `nietmijnpp01` (inactief) verloor `pp-media-users` (22:45:59) en `pp-pending-players` (22:46:44), elk een Model updated op de groep met POST `.../remove_user/`, eindstand 0 groepen. Tailscale: `group:minecraft-players` tijdelijk leeg (opgeslagen 22:50, ook de policytest van `BramDeBevere@github` tijdelijk omgekeerd), daarna had die identiteit geen route meer naar game01 en gaf 25565 False. Whitelist: `Bram383383` tijdelijk uit `MC_WHITELIST` in `game01/.env`, container opnieuw aangemaakt, join via 10.20.27.173 geweigerd met You are not white-listed on this server!. Alles hersteld en opnieuw bewezen (join via `game.pixelpeak.test` slaagt). Testsubject voor Tailscale en whitelist is de eigen speler, want `nietmijnpp01` heeft daar geen rechten (beslissing #38). `pp-pending-players` verdwijnt bij goedkeuren (beslissing #37). Bewijs: runbook sectie 22. Aandachtspunten: de serverlogtijden zijn waarschijnlijk UTC (⚠ niet gecontroleerd), en het bronadres in de serverlog is het echte clientadres (labpad 10.21.2.100, Tailscale 100.80.23.120) en niet 172.18.0.1 zoals in runbook sectie 13.

- **Sessies na deactivatie (stap 021.3, 2026-12-10):** getest met `pp-test-media` (wachtwoord gezet door de student, enkel bij hem). Een lopende sessie in een incognitovenster verdween uit de database nadat `akadmin` het account deactiveerde (1 sessie om 00:34:16, PATCH 00:35:29, 0 sessies om 00:35:59) en de browser keerde terug naar het inlogscherm. Een nieuwe login gaf een Failed login (00:37:22). Na heractivatie kwam de oude sessie niet terug, de nieuwe login gaf een nieuwe sessie. Een sessie duurt volgens de gegevens 24 uur vanaf het laatste gebruik (afgeleid). Het verdwijnen van de sessie laat geen eigen auditevent achter. Enkel Authentik-sessies zijn onderzocht, sessies in Jellyfin en de outpost volgen in 023.5, 024 en 026. Bewijs: runbook sectie 23, beslissing #39. Stap 021 is afgerond.

- **Jellyfin-container (stap 022.1, 2026-12-10):** container jellyfin (jellyfin/jellyfin:10.10.7) toegevoegd aan media01/compose.yml, netwerk media01-apps, limiet 1024m/1.0 cpu, media read-only gemount (bevestigd met docker exec jellyfin mount, ro), poort 8096 enkel op het labadres 10.20.27.172 (ss -tuln toont geen 0.0.0.0/*, dekt meteen 022.3). Nog geen library/testbestand (022.2), nog geen OIDC (stap 023, geblokkeerd). Beslissing #40. Bewijs: runbook sectie 24.

- **Jellyfin-library en direct play (stap 022.2 t.e.m. 022.4, 2026-12-10, stap 022 afgerond):** de testvideo `brementown-musicians.mp4` (Internet Archive-voorbeeld uit eis 6.8, 69553394 bytes, SHA-256 `1f2b214ad77b304330fd9d139b81dda9f8e60893a996935db7f0a8d42cca6c5e`, Public Domain Mark 1.0 op itemniveau) staat in `~/media01/jellyfin/media` en in de library `pp-testmedia` (type Home Videos and Photos). Startwizard voltooid, lokale beheerder `pp-jf-admin` (wachtwoord enkel bij de student). Direct play bewezen met Playback Info in Chrome (Direct afspelen, 0 verloren frames), een lege `/cache/transcodes` en `pgrep -a ffmpeg` zonder proces (`exitcode=1`); poort 8096 staat enkel op `10.20.27.172` (022.3). Aandachtspunten: de ServerName is nog de container-id, en 8096 was rechtstreeks bereikbaar vanaf de pc tot 023.6 (afgeschermd op 2026-12-11). Beslissing #41, bewijs: runbook sectie 25.

- **Adminapp (stap 024.1, 2026-12-10):** container adminapp (python:3.13-alpine) draait de meegeleverde opdracht/app.py ongewijzigd (SHA-256 identiek aan het origineel), map ./adminapp read-only op /app, netwerk media01-apps, limiet 128m/0.25 cpu, read_only, gebruiker 65534, cap_drop ALL, healthcheck op /healthz. Poort 8083 enkel op 10.20.27.172, afgeschermd met DOCKER-USER (RETURN voor edge01 10.20.27.171, DROP met --ctdir ORIGINAL), opgeslagen met netfilter-persistent. Getest op 2026-12-10, ook na herstart van media01: edge01 200 OK, de pc timeout (exitcode 28), join-page 8081 en join.pixelpeak.test onaangetast (200). De voor-meting vanaf de pc ontbreekt (commando per ongeluk op media01 uitgevoerd). Nog geen Traefik-route en geen forward auth (024.2); de app neemt zelfgezette X-Authentik-headers blind over, dus rechtstreekse toegang blijft dicht tot 024.4 het bewijst. Beslissing #42, bewijs: runbook sectie 26.

- **Jellyfin SSO-plugin en Authentik-route (stap 023.1, 2026-12-10):** plugin 9p4 SSO Authentication 3.5.2.4 draait op Jellyfin 10.10.7 (targetAbi 10.9.0.0 volgens de manifest, laadt zonder fout). Authentik is bereikbaar via `http://auth.pixelpeak.test` (Traefik-route `auth` naar `10.20.27.172:9000`, poort 9000 enkel vanaf edge01: edge01 302, pc timeout met exitcode 28). De Jellyfin-container bereikt Authentik via `extra_hosts` naar edge01 en haalt de discovery op. In Authentik bestaan applicatie en provider `pp-jellyfin` (strikte redirect-URI `http://jellyfin.pixelpeak.test/sso/OID/redirect/authentik`), in de plugin staat de provider `authentik` aan met HTTPS-discovery uit (geen TLS). Nog niet gedaan: geen login getest, geen route `jellyfin.pixelpeak.test`, geen groepsbinding of rolcontrole (023.2), de dubbele redirect-regel in de provider is niet opgeruimd en de scopes in de provider zijn niet apart gecontroleerd. De pluginversie is een aanname, de docent moet bevestigen (open vraag 4). Beslissing #43, bewijs: runbook sectie 27.

- **Jellyfin-login via Authentik en TLS voor auth.pixelpeak.test (stap 023.2, 2026-12-10):** de applicatie `pp-jellyfin` is aan de groep `pp-media-users` gebonden, de plugin heeft Roles `pp-media-users`, Role Claim `groups` en Enable Authorization aan, met enkel de map `pp-testmedia`. Traefik-route `jellyfin.pixelpeak.test` bestaat (http, naar 10.20.27.172:8096). Plugin 3.5.2.4 weigerde een http-endpoint (`HTTPS required`, ook met Disable OpenID HTTPS Discovery aan), daarom heeft `auth.pixelpeak.test` nu TLS met een eigen interne CA (`PixelPeak Lab CA`, certificaat geldig tot 2027-12-10, router `auth-secure`); Jellyfin vertrouwt de CA via een bundel en `SSL_CERT_FILE`, het OID Endpoint is `https://auth.pixelpeak.test/application/o/pp-jellyfin`. JEL-01 bewezen: `pp-test-media` logt in via Authentik, ziet enkel `pp-testmedia` en speelt `brementown-musicians` af. JEL-02 bewezen: `pp-test-playtester` krijgt van Authentik Toestemming geweigerd en er is geen Jellyfin-gebruiker aangemaakt. Beperkingen: de weigering komt van de Authentik-binding, de rolcontrole in de plugin is niet apart getest; in de Authentik-events is geen apart weigeringsevent gezien (023.3); de waarschuwing InvalidAuthProvider is niet onderzocht. De live Traefik-compose (map /home/bram/traefik) week af van de repo (docker.sock-mount) en is gelijkgetrokken. Beslissing #44, bewijs: runbook sectie 28.

- **Auditevents login, weigering en beheer (stap 023.3, 2026-12-10):** een toegelaten Jellyfin-login geeft in Authentik twee events, login en authorize_application (pp-test-media 13:29:54, 13:32:47 en 13:37:15 lokaal). De geweigerde pp-test-playtester (13:40:20) heeft enkel een login en geen authorize_application; de weigering heeft geen eigen event. In de serverlog (UTC) geeft authorize voor de geweigerde gebruiker status 200 zonder token- of userinfo-aanvraag, tegenover 302 gevolgd door token en userinfo (beide 200) voor de toegelaten gebruiker. Mislukte logins zijn login_failed (gebruikersnaam pp-testmedia 13:36:35 en 13:36:43, ⚠ afgeleid: vergissing met de librarynaam; akadmin 12:06:01). Beheerwijzigingen staan als model_created en model_updated met methode en pad, zonder diff: provider en applicatie pp-jellyfin (12:12:32 tot 12:22:38) en de groepsbinding (12:47:50). Beperkingen: de weigering is enkel indirect aantoonbaar; wijzigingen in de Jellyfin-pluginconfiguratie staan niet in Authentik; client_ip is 172.18.0.1. Bewijs: runbook sectie 29.

- **Break-glassaccount (stap 023.4, 2026-12-10):** het bestaande lokale Jellyfin-account `pp-jf-admin` is het break-glassaccount, geen apart tweede account (beslissing #45). In de Jellyfin-database (alleen-lezen kopie, daarna verwijderd): provider DefaultAuthenticationProvider (lokaal), wachtwoord ingesteld, recht 0 aan (administrator, bevestigd doordat het Controlepaneel zichtbaar was); de enige andere Jellyfin-gebruiker `pp-test-media` is een SSO-gebruiker zonder dat recht. Een lokale login via `http://10.20.27.172:8096` slaagde (Controlepaneel zichtbaar, Jellyfin-activiteit en log `Authentication request for pp-jf-admin has succeeded`, bronadres 10.21.2.100) en gaf 0 treffers in de serverlog van Authentik. Het wachtwoord is volgens de student een labwachtwoord dat nergens anders wordt gebruikt en staat niet in de repo. Beperkingen: nog niet getest tijdens een Authentik-uitval (026); de login ging toen rechtstreeks naar poort 8096; na 023.6 is hij opnieuw getest via `jellyfin.pixelpeak.test` (2026-12-11, geslaagd, runbook sectie 32); het lockoutgedrag is niet getest; het account is ook de dagelijkse beheerder. Bewijs: runbook sectie 30, `docs/access/break-glass.md`.

- **Deactivatie en sessies in Jellyfin (stap 023.5, 2026-12-10):** na het deactiveren van `pp-test-media` in Authentik (23:45:43 lokaal) bleef de lopende Jellyfin-sessie werken (de video bleef spelen, volgens de student) en kon er niet opnieuw ingelogd worden (`login_failed` 23:46:31). In Authentik: account inactief en 0 sessies. In Jellyfin staan de aanmeldingen van `pp-test-media` nog in de tabel `Devices`, met activiteit na de deactivatie (22:46:28 UTC). Gevolg: bij offboarding moet ook de Jellyfin-aanmelding ingetrokken worden. Het intrekken via het Dashboard (Apparaten) is niet getest, de student gaat ervan uit dat het werkt. Bewijs: runbook sectie 31, docs/access/enrollment-lifecycle.md.

- **Backendisolatie Jellyfin en hertest logins (stap 023.6, 2026-12-11, stap 023 afgerond):** DOCKER-USER-regels voor poort 8096 op media01 (RETURN voor edge01 10.20.27.171, DROP met --ctdir ORIGINAL voor de rest), opgeslagen met netfilter-persistent, geen wijziging in de poortpublicatie. PRX-02 bewezen: voor de afscherming gaf de pc 302 (exitcode 0), erna een timeout (exitcode 28); edge01 kreeg rechtstreeks en via Traefik 302, ook na een herstart van media01 (alle zes de containers Up, de vijf met healthcheck healthy). Opnieuw getest via `jellyfin.pixelpeak.test`: de break-glasslogin `pp-jf-admin` slaagt (Controlepaneel zichtbaar, Jellyfin-log en Activiteit) en de SSO-login van `pp-test-media` slaagt volgens de student (enkel `pp-testmedia`, afspelen werkt). `pp-test-media` is geheractiveerd (database: is_active t). Beperkingen: via Traefik toont Jellyfin als bronadres edge01 (10.20.27.171) in plaats van de pc (open probleem 11); de SSO-hertest is een waarneming van de student zonder screenshot of logregel; het Tailscale-pad naar 8096 is niet apart getest (afgeleid: Jellyfin luistert enkel op 10.20.27.172). Bewijs: runbook sectie 32.

- **Adminapp achter forward auth (stap 024.2, 2026-12-11):** Traefik-route admin.pixelpeak.test met forward auth via de embedded outpost (router admin-outpost voor /outpost.goauthentik.io/ en router admin met middleware admin-auth naar 10.20.27.172:8083). Applicatie pp-admin is gebonden aan pp-it-admins. Positief: pp-test-itadmin ziet de adminapp met de headers. Negatief: pp-test-media krijgt "Toestemming geweigerd" en bereikt de adminapp niet. Nog niet: TOTP (024.3), header-spoofing (024.4), fail-closed (024.5). De outpost stuurde eerst naar localhost:9000; opgelost via authentik_host (decisions-log #46). Bewijs: runbook sectie 33.

- **TOTP als step-up MFA op de adminapp (stap 024.3, 2026-12-20):** de bestaande flow `pp-admin-authorization` met stage `pp-admin-mfa` (Authenticator Validation Stage, enkel TOTP, threshold seconds=0, Not configured action Deny) dwingt TOTP af. Voor `pp-test-itadmin` is een TOTP-apparaat ingeschreven (`TOTP Authenticator`). Test: twee foute codes gaven login_failed op de stage `pp-admin-mfa` (11:27:37 en 11:27:52) en geen toegang, de juiste code gaf authorize_application voor `pp-admin` (11:28:16) en de adminapp toonde de headers met groep pp-it-admins. Klokcontrole voor de test: pc en media01 verschillen 1 seconde, media01 is gesynchroniseerd. Beperkingen: de adminapp-log toonde geen regel voor de test (onverklaard, ⚠), Not configured action Deny is niet getest, flow en stage stonden niet in de repo en hun herkomst is niet onderzocht. Beslissing #47, bewijs: runbook sectie 34.

- **Header-spoofingtest adminapp (stap 024.4, 2026-12-22):** IAM-02 geslaagd. Zonder login geven valse X-Authentik-headers een 302 naar Authentik; rechtstreeks naar 10.20.27.172:8083 geeft de pc een timeout (exitcode 28); met een geldige login als pp-test-itadmin ontving de adminapp ondanks de valse waarden akadmin en nep-groep de echte gebruiker en groep pp-it-admins. De adminapp-log bleef leeg (onverklaard). Bewijs: runbook sectie 35.

- **Fail-closed adminapp (stap 024.5, 2026-12-22):** met authentik-server gestopt (de embedded outpost draait daarin) gaf admin.pixelpeak.test HTTP 500, zowel voor een bestaande sessie als voor een nieuw verzoek met valse X-Authentik-headers; de adminapp zelf bleef healthy. Na de start werkte dezelfde sessie weer zonder nieuwe login. Stap 024 is afgerond. Bewijs: runbook sectie 36.

- **Forward auth op de wereldkaart (stap 025.1, 2026-12-22):** `map.pixelpeak.test` zit achter de embedded outpost, applicatie `pp-map` gebonden aan `pp-map-viewers`. Zonder login 302 naar Authentik; join 200 en admin 302 ongewijzigd. MAP-01 en MAP-02 geslaagd (025.2); MAP-03 (spoofing) geslaagd (025.3); fail-closed geslaagd (025.4). Stap 025 is afgerond. Runbook sectie 37, beslissing #48.

- **Fail-closed (stap 026, FAIL-01, 2026-12-22):** met authentik-server gestopt gaven een nieuwe Jellyfin-SSO-login een fout, de adminapp en de wereldkaart 500 en de uitnodigingspagina 200; na de start werkten de drie logins weer. De break-glasslogin `pp-jf-admin` werkte tijdens de uitval. Bewijs en beperkingen: runbook sectie 41.

## Open problemen (belangrijkste eerst)

1. **dnsmasq-lab en dnsmasq-ts botsen bij gelijktijdige (her)start** op hetzelfde pidbestand `/var/run/dnsmasq.pid`: de tweede instantie faalt een seconde en systemd start hem vanzelf opnieuw. Gezien op 2026-12-07, geen blijvende schade. Oplossing: een eigen `pid-file` per instantie in de twee conf-bestanden en services, nog niet gedaan.
2. **Deadline 3 januari 2027.** SEC-01 staat op FAIL zolang de Proxmox-host voor gasten bereikbaar is.

3. **Klokverschil tussen media01 en de pc:** het Authentik-dashboard (2026-12-09) toont de waarschuwing "Server en client liggen meer dan 5 seconden uit elkaar". Gecontroleerd op 2026-12-20: de UTC-klokken van de pc en media01 verschilden 1 seconde (binnen de SSH-vertraging), media01 meldt System clock synchronized: yes en NTP service: active, en TOTP werkte (024.3). De waarschuwing in het dashboard zelf is niet opnieuw bekeken. Geen blokkade.

4. **12 policy-bindings in Authentik niet onderzocht (2026-12-09):** ze hangen niet aan een groep of gebruiker, vermoedelijk standaardbindings van Authentik zelf, maar dat is niet bevestigd. Laag risico, te bekijken bij stap 021 of 025.

5. (2026-12-22: kaart via het labpad weer 200, Tailscale-status niet opnieuw bekeken) **game01 stond offline in Tailscale (2026-12-10, ongeveer 11:11):** tailscale status op de pc toonde game01 als offline, last seen 13m ago. Niet onderzocht (buiten 024.1). Controleer of de VM draait en of Minecraft en de wereldkaart bereikbaar zijn voor je 025 of een test op game01 doet.

6. **Leeg SSO-item in de Jellyfin-plugin (2026-12-10):** `SSO-Auth.xml` bevat naast `authentik` een uitgeschakeld item met een lege naam (`<string />`), ontstaan doordat instellingen zonder Load Provider zijn opgeslagen. Onschadelijk (Enabled false), nog niet opgeruimd.
7. **Waarschuwing InvalidAuthProvider (2026-12-10):** elke SSO-login geeft in de Jellyfin-log `User ... was found with invalid/missing Authentication Provider ... Assigning user to InvalidAuthProvider`. Login en afspelen werken, niet onderzocht.
8. **TLS-restanten (2026-12-10):** de http-router `auth` bestaat nog naast `auth-secure`, de pc vertrouwt de CA niet (certificaatwaarschuwing, doorgeklikt), het certificaat en de CA verlopen op 2027-12-10 en de CA-sleutel staat enkel op edge01 in `~/pki`.

9. **Opgelost in 024.2 (2026-12-11, decisions-log #46):** pp-admin is gebonden aan pp-it-admins en bediend door de outpost. Oorspronkelijke melding: applicatie pp-admin in Authentik (2026-12-10, 14:28:57 lokaal): een auditevent toont dat akadmin een applicatie pp-admin aanmaakte (POST /api/v3/core/applications/). Dit staat niet in de repo, STATUS.md of docs/access/authentik-namen.md. Hoort vermoedelijk bij 024.2 (⚠ niet onderzocht). Niet aangeraakt in 023.3; leg het vast bij 024.2.

10. **Wachtwoordveld bij een SSO-gebruiker (2026-12-10):** in de Jellyfin-database heeft `pp-test-media` (provider SSOController) een ingevuld wachtwoordveld. ⚠ Niet onderzocht: wat de plugin daar zet en of daarmee lokaal ingelogd kan worden is onbekend. Te bekijken bij 023.5 of 023.6.

11. **Bronadres in Jellyfin via Traefik (2026-12-11):** Jellyfin Activiteit toont voor logins via `jellyfin.pixelpeak.test` het adres van edge01 (10.20.27.171) in plaats van het echte clientadres (10.21.2.100 bij directe logins). Jellyfin vertrouwt de proxy niet (bekende proxies en forwarded headers niet onderzocht). Beperkt de herleidbaarheid in de Jellyfin-audit; niet opgelost, laag risico, niet onderzocht in 026, te bekijken bij 033.

## Openstaande vragen aan de docent

Mag er een firewall op de Proxmox-host, zodat alleen de beheerders 8006 en 22 bereiken?

## Recente beslissingen (zie `docs/architecture/decisions/decisions-log.md` voor het volledige logboek)

- #16: Split DNS via twee aparte dnsmasq-instanties (labadres + tailscale0), niet één.
- #17: Traefik-entrypoints op `0.0.0.0` (geen aparte lokaal/tailscale-entrypoints nodig).
- #18: Traefik Docker-provider uitgeschakeld (API-versiefout, niet nodig — alle backends zijn extern).
- #19: Backendisolatie via `DOCKER-USER` + `-m conntrack --ctorigdstport` i.p.v. `--dport` (aangevuld met `--ctdir ORIGINAL`, zie #20).
- #20: de DROP-regel krijgt `--ctdir ORIGINAL`, omdat de eerste versie ook de antwoordpakketten van de container blokkeerde (zie decisions-log #20).
- #21: Minecraft-image `itzg/minecraft-server:2026.9.2`, vanilla 26.1.2, geen mods.
- #22: poort 25565 op alle interfaces van game01 (de oorspronkelijke tekst van 015.4 sloot het Tailscale-pad uit).
- #23: whitelist via `.env` (`MC_WHITELIST`), niet in Git.
- #24: Split DNS-record `game.pixelpeak.test` naar game01 (lab: 10.20.27.173, tailnet: 100.68.78.106).
- #26: poort 25565 op game01 blijft bewust bereikbaar via het labpad zonder Tailscale (aanvaard bij stap 016).
- #27: wereldkaart (stap 017) via een eigen, eenmalig Python-script op de bestaande .mca-regionbestanden, geen serverplugin, geen continu renderproces.
- #28: wereldkaart-webcontainer nginx:1.27-alpine, enkel gebonden op het labadres van game01 (10.20.27.173:8082).
- #29: backendisolatie wereldkaart (stap 018): zelfde DOCKER-USER-recept als #19/#20, poort 8082 op game01, enkel edge01 mag erbij.

- #44: TLS enkel voor `auth.pixelpeak.test` met een eigen interne CA, omdat de Jellyfin SSO-plugin http weigert (stap 023.2).
- #45: het bestaande lokale Jellyfin-account `pp-jf-admin` is het break-glassaccount, geen apart tweede account (stap 023.4).

## Enrollmentflow (stap 020.3 en 020.4, afgerond 2026-12-09)

- **Oorzaak van de crash gevonden en opgelost:** de Prompt Stage `pp-enrollment-prompt` had bij Validation Policies 15 policies voorgeselecteerd. Leeggemaakt, daarna slaagde de registratie. Beslissing #35, runbook sectie 19.
- **IAM-03 geslaagd:** registratie met een eenmalige uitnodiging maakt een inactief account in `pp-pending-players`. **IAM-04 geslaagd:** hergebruikte, ongeldige en verlopen uitnodiging worden alle drie geweigerd, zonder extra account.
- **IAM-05 voor zover nu mogelijk:** een inactief account kan niet inloggen; na activeren geen applicaties en geen beheer. Het volledige bewijs voor Jellyfin, kaart, adminapp en Minecraft kan pas in 023 tot en met 025, en hoort dan ook in de testmatrix (027).
- **Open punt:** in de Authentik-events staat als Client IP `172.20.0.1` (waarschijnlijk de Docker-gateway), niet het IP van de pc. Dit beperkt de herleidbaarheid in de audit en is nog niet onderzocht.
- **Staat nu:** `nietmijnpp01` en `pp-demo-candidate11` bestaan nog, beide inactief, bewust bewaard als bewijs. De volgende chat beslist of ze weg moeten.

## Exacte volgende actie

2026-12-29: 033.2 t.e.m. 033.5 gedaan (uitleg in docs/architecture/verdediging.md). GEBLOKKEERD: 033.1 wacht op antwoord docent over een firewall op de Proxmox-host (SEC-01). Deadline 3 januari 2027.

Stap 032 en 034 zijn afgerond. Volgende actie: 033.1, de eindcheck (sectie 15 van de opdracht). Bezig: op 2026-12-28 stonden alle 10 containers op edge01, media01 en game01 op Up; Git-geschiedenis op geheime bestanden en tokenpatronen nagekeken: niets gevonden; persoonsgegevens: zie decisions-log #55. Open voor 033.1 is enkel SEC-01 (Proxmox-host). 033.2 gedaan (slotvraag in procesdossier.md). 033.3 afgesloten (enrollment geoefend, rest niet opnieuw, keuze student). Volgende: 033.4 en 033.5.


Stap 028 is afgerond: docs/operations/incident-report.md (incident uit stap 014). Stap 029 is afgerond (docs/testing/risk-register.md); stap 030 is afgerond (docs/architecture/overview.md); stap 031.1 is gedaan (docs/architecture/procesdossier.md, beslissing #52); 031.2 ook; 031.3 en de bronnen ook; stap 031 is afgerond; stap 032 is afgerond.

Testmatrix: 27 PASS en 1 FAIL. SEC-01: SSH op de VM's is dicht voor gasten (runbook sectie 45), de Proxmox-host nog niet; toestemming van de docent nodig. T-05 (Jellyfin-aanmelding na deactivatie) staat nog open.

Aandachtspunten:
- authentik_host van de embedded outpost staat op https://auth.pixelpeak.test via een directe SQL-update (decisions-log #46). Controleer dit in de interface: Applications > Outposts > authentik Embedded Outpost.
- Het live bestand /etc/traefik/dynamic/dynamic.yml is vervangen. De reservekopie staat op edge01 in /home/bram/dynamic.yml.voor-admin.
- Het pad van admin.pixelpeak.test loopt over HTTP (web), net als de andere routes behalve auth. TLS is bonus.
- De login_failed van pp-test-media om 14:24:59 (2026-12-11) is niet onderzocht.
- Het Tailscale-pad naar admin.pixelpeak.test is niet getest.
- De adminapp-log toonde bij de tests van 024.3 en 024.4 geen regel. Onverklaard.
- Het TOTP-apparaat van pp-test-itadmin heet `TOTP Authenticator`. De seed staat enkel bij de student.

## Updatehistoriek

- Laatst bijgewerkt (nieuwste): 2026-12-28, stap 032 afgerond (bijdrage- en reflectienota), volgende actie 033.
- Eerder: 2026-12-28, stap 031 afgerond (procesdossier), volgende actie 032.
- Eerder: 2026-12-28, stap 031.3 gedaan (reflectie en ontwerpkeuzes), 031 nog open: bronnen (eis 9.1).
- Eerder: 2026-12-28, stap 031.2 gedaan (problemen en bijsturingen), volgende actie 031.3.
- Eerder: 2026-12-28, stap 031.1 gedaan (docs/architecture/procesdossier.md), volgende actie 031.2.
- Eerder: 2026-12-27, SEC-01 getest (FAIL), zonematrix verbeterd, deadline 3 januari 2027, volgende actie 031.
- Eerder: 2026-12-27, stap 030 afgerond (architectuuroverzicht), volgende actie 031.
- Eerder: 2026-12-27, stap 030.1 gedaan (architectuurschema), volgende actie 030.2.
- Eerder: 2026-12-22, stap 029 afgerond (risicoregister), volgende actie 030.
- Eerder: 2026-12-22, stap 029.1 gedaan (risico-inventaris), volgende actie 029.2.
- Eerder: 2026-12-22, stap 028 afgerond (incidentrapport), volgende actie 029.
- Eerder: 2026-12-22, stap 027 afgerond, volgende actie 028.
- Eerder: 2026-12-22, stap 027.2 bezig (IAM-05 PASS), volgende actie SEC-02.
- Eerder: 2026-12-22, stap 027.2 bezig (VPN-01 en VPN-04 PASS), volgende actie IAM-05.
- Eerder: 2026-12-22, stap 027.1 gedaan (testmatrix), volgende actie 027.2.
- Eerder: 2026-12-22, stap 026 afgerond (FAIL-01), volgende actie 027.
- Eerder: 2026-12-22, stap 025.4 gedaan, daarmee stap 025 afgerond, volgende actie 026.
- Eerder: 2026-12-22, stap 025.3 gedaan (MAP-03), volgende actie 025.4.
- Eerder: 2026-12-22, stap 025.2 gedaan (MAP-01 en MAP-02), volgende actie 025.3.
- Eerder: 2026-12-22, stap 025.1 gedaan (forward auth op map.pixelpeak.test), volgende actie 025.2.
- Eerder: 2026-12-22, stap 024.5 afgerond (fail-closed adminapp), daarmee stap 024 afgerond, volgende actie 025.1.
- Eerder: 2026-12-22, stap 024.4 afgerond (header-spoofingtest adminapp, IAM-02), volgende actie 024.5.
- Eerder: 2026-12-20, stap 024.3 afgerond (TOTP als step-up MFA op de adminapp, IAM-01), volgende actie 024.4.
- Eerder: 2026-12-11, stap 024.2 afgerond (Traefik-route admin met forward auth, groep pp-it-admins), volgende actie 024.3.
- Eerder: 2026-12-11, stap 023.6 afgerond (backendisolatie van poort 8096, PRX-02), daarmee stap 023 afgerond, volgende actie 024.2.
- Eerder: 2026-12-11, stap 023.5 afgerond (deactivatie en sessies in Jellyfin), volgende actie 023.6.
- Eerder: 2026-12-10 (nacht), stap 023.4 afgerond (break-glassaccount pp-jf-admin), volgende actie 023.5.
- Eerder: 2026-12-10 (nacht), stap 023.3 afgerond (auditevents voor login, deny en beheer), volgende actie 023.4.
- Eerder: 2026-12-10 (avond), stap 023.2 afgerond (Jellyfin-login via Authentik, JEL-01 en JEL-02, TLS voor auth.pixelpeak.test), volgende actie 023.3.
- Eerder: 2026-12-10 (middag), stap 023.1 afgerond (SSO-plugin 3.5.2.4, route auth.pixelpeak.test, provider pp-jellyfin), volgende actie 023.2.
- Eerder op 2026-12-10 (ochtend): stap 024.1 afgerond (adminapp draait, poort 8083 afgeschermd), volgende actie 024.2.
- Eerder op 2026-12-10 (nacht), stap 022 afgerond (022.2 t.e.m. 022.4), volgende actie 024 (023 is geblokkeerd).
- Eerder op 2026-12-10 (nacht): stap 022.1 afgerond, volgende actie 022.2.
- Eerder op 2026-12-10 (nacht): stap 021 afgerond (021.3 gedaan), volgende actie 022.
- Eerder op 2026-12-10 (nacht): stap 021.2 afgerond.
- Eerder op 2026-12-09 (nacht): stap 021.1 afgerond.
- Eerder op 2026-12-09 (avond): stap 020 afgerond (020.5 met voorlopig bewijs, het volledige bewijs volgt in 023 en 025).
- Laatst bijgewerkt: 2026-12-09, door AI-chat die stap 020 (Authentik: groepen, testidentiteiten, enrollmentflow) startte: 020.1 en 020.2 gedaan.
- Eerder op 2026-12-09: stap 019 (019.1 t.e.m. 019.4).
- Eerder op 2026-12-08: stap 018 en stap 017.
- Eerder op 2026-12-07: stap 016, stap 015 en stap 013. Op 2026-12-06: stap 011.4 en stap 014.
