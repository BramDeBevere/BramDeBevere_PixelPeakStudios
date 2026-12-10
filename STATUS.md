# STATUS

Laatst bijgewerkt (nieuwste): 2026-12-10 (nacht), stap 022 afgerond (022.2 t.e.m. 022.4), volgende actie 024 (023 is geblokkeerd). Eerder op 2026-12-10 (nacht): stap 022.1 afgerond, volgende actie 022.2. Eerder op 2026-12-10 (nacht): stap 021 afgerond (021.3 gedaan), volgende actie 022. Eerder op 2026-12-10 (nacht): stap 021.2 afgerond. Eerder op 2026-12-09 (nacht): stap 021.1 afgerond. Eerder op 2026-12-09 (avond): stap 020 afgerond (020.5 met voorlopig bewijs, het volledige bewijs volgt in 023 en 025).
Laatst bijgewerkt: 2026-12-09, door AI-chat die stap 020 (Authentik: groepen, testidentiteiten, enrollmentflow) startte: 020.1 en 020.2 gedaan. Eerder op 2026-12-09: stap 019 (019.1 t.e.m. 019.4). Eerder op 2026-12-08: stap 018 en stap 017. Eerder op 2026-12-07: stap 016, stap 015 en stap 013. Op 2026-12-06: stap 011.4 en stap 014.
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

- **Jellyfin-container (stap 022.1, 2026-12-10):** container jellyfin (jellyfin/jellyfin:10.10.7) toegevoegd aan media01/compose.yml, netwerk media01-apps, limiet 1024m/1.0 cpu, media read-only gemount (bevestigd met docker exec jellyfin mount, o), poort 8096 enkel op het labadres 10.20.27.172 (ss -tuln toont geen 0.0.0.0/*, dekt meteen 022.3). Nog geen library/testbestand (022.2), nog geen OIDC (stap 023, geblokkeerd). Beslissing #40. Bewijs: runbook sectie 24.

- **Jellyfin-library en direct play (stap 022.2 t.e.m. 022.4, 2026-12-10, stap 022 afgerond):** de testvideo `brementown-musicians.mp4` (Internet Archive-voorbeeld uit eis 6.8, 69553394 bytes, SHA-256 `1f2b214ad77b304330fd9d139b81dda9f8e60893a996935db7f0a8d42cca6c5e`, Public Domain Mark 1.0 op itemniveau) staat in `~/media01/jellyfin/media` en in de library `pp-testmedia` (type Home Videos and Photos). Startwizard voltooid, lokale beheerder `pp-jf-admin` (wachtwoord enkel bij de student). Direct play bewezen met Playback Info in Chrome (Direct afspelen, 0 verloren frames), een lege `/cache/transcodes` en `pgrep -a ffmpeg` zonder proces (`exitcode=1`); poort 8096 staat enkel op `10.20.27.172` (022.3). Aandachtspunten: de ServerName is nog de container-id, en 8096 is nog rechtstreeks bereikbaar vanaf de pc tot 023.6. Beslissing #41, bewijs: runbook sectie 25.

## Open problemen (belangrijkste eerst)

1. **dnsmasq-lab en dnsmasq-ts botsen bij gelijktijdige (her)start** op hetzelfde pidbestand `/var/run/dnsmasq.pid`: de tweede instantie faalt een seconde en systemd start hem vanzelf opnieuw. Gezien op 2026-12-07, geen blijvende schade. Oplossing: een eigen `pid-file` per instantie in de twee conf-bestanden en services, nog niet gedaan.
2. **Openstaande vragen aan de docent** (nog niet gesteld/beantwoord — zie hieronder). Tot een antwoord binnen is, werkt het project verder op basis van gedocumenteerde aannames.

3. **Klokverschil tussen media01 en de pc:** het Authentik-dashboard (2026-12-09) toont de waarschuwing "Server en client liggen meer dan 5 seconden uit elkaar". Dit is onzeker en nog niet onderzocht. Het kan TOTP in stap 024 verstoren. Te controleren met timedatectl op media01 en de klok van de pc, voor stap 024.

4. **12 policy-bindings in Authentik niet onderzocht (2026-12-09):** ze hangen niet aan een groep of gebruiker, vermoedelijk standaardbindings van Authentik zelf, maar dat is niet bevestigd. Laag risico, te bekijken bij stap 021 of 025.

## Openstaande vragen aan de docent (nog niet gesteld)

1. Mag dit project solo uitgevoerd worden, en met welke scope (volledige opdracht of verminderd)?
2. Wat is de deadline?
3. Moet de buitenste Proxmox-VM (adres `.170`) ook binnen het groepsblok vallen, of volstaat het bestaande beheeradres `.8`?
4. Welke versie van de Jellyfin SSO/OIDC-plugin is goedgekeurd voor gebruik?
5. Welk labsubnet of welke testclient geldt precies als "publiek"/Guest/Staff voor de uitnodigingspagina en de zones-matrix?
6. (Vervallen op 2026-12-07: de student heeft een gelicentieerde client en 015.5 is geslaagd.)
7. Is, indien nodig, een zwaardere wereldkaartrenderer toegestaan (vereist vooraf goedkeuring volgens de opdracht)?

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

## Enrollmentflow (stap 020.3 en 020.4, afgerond 2026-12-09)

- **Oorzaak van de crash gevonden en opgelost:** de Prompt Stage `pp-enrollment-prompt` had bij Validation Policies 15 policies voorgeselecteerd. Leeggemaakt, daarna slaagde de registratie. Beslissing #35, runbook sectie 19.
- **IAM-03 geslaagd:** registratie met een eenmalige uitnodiging maakt een inactief account in `pp-pending-players`. **IAM-04 geslaagd:** hergebruikte, ongeldige en verlopen uitnodiging worden alle drie geweigerd, zonder extra account.
- **IAM-05 voor zover nu mogelijk:** een inactief account kan niet inloggen; na activeren geen applicaties en geen beheer. Het volledige bewijs voor Jellyfin, kaart, adminapp en Minecraft kan pas in 023 tot en met 025, en hoort dan ook in de testmatrix (027).
- **Open punt:** in de Authentik-events staat als Client IP `172.20.0.1` (waarschijnlijk de Docker-gateway), niet het IP van de pc. Dit beperkt de herleidbaarheid in de audit en is nog niet onderzocht.
- **Staat nu:** `nietmijnpp01` en `pp-demo-candidate11` bestaan nog, beide inactief, bewust bewaard als bewijs. De volgende chat beslist of ze weg moeten.

## Exacte volgende actie

Stap 024 (Adminapp + forward auth + TOTP), want 022 is af en 023 is GEBLOKKEERD (pluginversie, open vraag 4). Begin bij deeltaak 024.1: `opdracht/app.py` (zie `opdracht/README.md` en eis 6.9) als container op media01, poort niet breed gepubliceerd. Lees eerst de sectie van 024 in STAPPENPLAN.md, eis 6.9 van de opdracht en `opdracht/app.py`.

Voor 024.3 (TOTP) eerst open probleem 3 onderzoeken: het klokverschil tussen media01 en de pc (`timedatectl` op media01 en de klok van de pc).

Aandachtspunten:

- **Geen deeltaak voor de Jellyfin-route in Traefik (ontbrekend in het stappenplan):** `docs/access/reverse-proxy.md` plant `jellyfin.pixelpeak.test` voor "022/023" en noemt ook de ontbrekende WebSocket-/forwarded-headerconfiguratie, maar 022 en 023 bevatten geen deeltaak die de route aanmaakt. Zonder die route kan VPN-01 niet. De student beslist waar ze komt (bijvoorbeeld bij 023.6).
- **PRX-02 hangt aan een geblokkeerde stap:** de backendisolatie van 8096 staat in 023.6, maar vraagt geen plugin. Ze kan vooruit gehaald worden; de student beslist dat.
- **023.4:** `pp-jf-admin` bestaat al als lokale Jellyfin-beheerder; leg bij 023.4 vast of dat het break-glassaccount wordt.
- **023.5:** ook de sessies in Jellyfin onderzoeken (runbook sectie 23, beperking 1).
- **023 en 025:** elke applicatie expliciet aan een groep binden (runbook sectie 20).
- **Opruimen na 021.3:** sluit het incognitovenster van `pp-test-media` (de sessie verloopt vanzelf). `pp-test-media` is actief en heeft een wachtwoord, de andere vier testgebruikers nog niet.
