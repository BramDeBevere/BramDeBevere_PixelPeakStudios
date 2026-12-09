# STATUS

Laatst bijgewerkt: 2026-12-09, door AI-chat die stap 020 (Authentik: groepen, testidentiteiten, enrollmentflow) startte: 020.1 en 020.2 gedaan. Eerder op 2026-12-09: stap 019 (019.1 t.e.m. 019.4). Eerder op 2026-12-08: stap 018 en stap 017. Eerder op 2026-12-07: stap 016, stap 015 en stap 013. Op 2026-12-06: stap 011.4 en stap 014. Verdergezet op 2026-12-09 (avond): 020.3 (flow, stages, binding, testuitnodiging) opgebouwd, 020.4 (eerste testregistratie, IAM-03) loopt vast op een nog niet opgeloste Authentik-fout, zie de nieuwe sectie "Lopend onderzoek 020.4" onderaan dit bestand.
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

## Open problemen (belangrijkste eerst)

1. **dnsmasq-lab en dnsmasq-ts botsen bij gelijktijdige (her)start** op hetzelfde pidbestand `/var/run/dnsmasq.pid`: de tweede instantie faalt een seconde en systemd start hem vanzelf opnieuw. Gezien op 2026-12-07, geen blijvende schade. Oplossing: een eigen `pid-file` per instantie in de twee conf-bestanden en services, nog niet gedaan.
2. **Openstaande vragen aan de docent** (nog niet gesteld/beantwoord — zie hieronder). Tot een antwoord binnen is, werkt het project verder op basis van gedocumenteerde aannames.

3. **Klokverschil tussen media01 en de pc:** het Authentik-dashboard (2026-12-09) toont de waarschuwing "Server en client liggen meer dan 5 seconden uit elkaar". Dit is onzeker en nog niet onderzocht. Het kan TOTP in stap 024 verstoren. Te controleren met timedatectl op media01 en de klok van de pc, voor stap 024.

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

## Lopend onderzoek 020.4 (niet opgelost - hier verdergaan in een nieuwe chat)

TL;DR voor een nieuwe chat: lees dit hele stuk, maar de allereerste letterlijke actie waar we nu staan is: in Chrome, ingelogd als akadmin, naar Flows and Stages > Stages > `pp-enrollment-prompt` > Edit Stage, helemaal naar onderen scrollen voorbij `Fields`, en kijken of er een veld `Validation Policies` bestaat en wat erin staat. Dat is nog niet gecontroleerd en nog niets is hieraan aangepast. Alles daarna (nieuwe test, IAM-04, IAM-05) wacht hierop.

Context: 020.3 (enrollmentflow bouwen) is structureel klaar. 020.4 (testen) is gestart maar loopt vast op een fout tijdens de eerste testregistratie (IAM-03). Dit stuk bevat alles wat al geprobeerd is, zodat een nieuwe chat niets hoeft te herhalen.

### Wat is opgebouwd (020.3, werkt tot hiertoe zonder foutmelding)

- Flow: `pp-enrollment` (Name "PixelPeak enrollment", Title "PixelPeak Enrollment", Designation Enrollment, Authentication "No requirement").
- Stages, aangemaakt en in deze volgorde gebonden aan de flow (Stage Bindings):
  - Order 10: `pp-enrollment-invitation` (Invitation Stage, "Continue flow without invitation" UIT - verplichte uitnodiging).
  - Order 20: `pp-enrollment-prompt` (Prompt Stage) met 5 eigen Prompts (bewust niet de vergrendelde standaardvelden van Authentik hergebruikt): `pp-enrollment-field-username` (Field Key `username`, Order 100), `pp-enrollment-field-name` (`name`, Order 200), `pp-enrollment-field-email` (`email`, Order 300), `pp-enrollment-field-password` (`password`, Order 400), `pp-enrollment-field-password-repeat` (`password_repeat`, Order 500).
  - Order 30: `pp-enrollment-write` (User Write Stage). Instellingen: "User creation mode" = Create users when required, "Create users as inactive" = AAN (bewuste keuze: een nieuw, nog niet goedgekeurd account kan dan helemaal niet inloggen - een IT-beheerder moet het account later dus zowel activeren als de juiste groep toekennen), "User type" = Internal, "Group" = `pp-pending-players` (nieuwe gebruikers komen automatisch in deze groep). Bewust geen User Login stage na de write-stage toegevoegd: de flow eindigt na de registratie zonder de kandidaat automatisch in te loggen (sowieso niet mogelijk zolang het account inactief staat).
  - Alle drie de Stage Bindings: Invalid response behavior RETRY, Policy engine mode ANY, geen policies toegevoegd op het niveau van de binding zelf (er bestaat op dat scherm geen apart Policies-veld, enkel Order, Evaluate when flow is planned/stage is run, Invalid response behavior, Policy engine mode).
- Flow-niveau "Policy / Group / User Bindings"-tabblad van `pp-enrollment`: leeg ("No Policies bound").
- Testuitnodiging: `pp-test-enrollment-01` aangemaakt onder Directory > Invitations, Flow = `pp-enrollment`, Single use AAN, Expires kort (ongeveer 1 uur geldig vanaf aanmaak rond 2026-12-09 10:58 lokale tijd). Link nooit gedeeld/getoond. Nog te controleren of deze nog bestaat (zie verderop).

### Wat faalde (eerste testregistratie, IAM-03)

Incognitovenster, uitnodigingslink geopend, formulier ingevuld: gebruikersnaam `pp-demo-candidate1`, naam `Demo Candidate`, e-mail `pp-demo-candidate1@example.invalid`, wachtwoord lokaal gekozen (niet gedeeld). Na "Doorgaan": foutpagina met onder andere `'flow_plan'` en `'AnonymousUser' object has no attribute 'group_attributes'`, plus een generieke melding "Access the authentik setup by navigating to http://localhost:9000/".

### Wat al onderzocht en uitgesloten is (niet opnieuw proberen)

1. Server-/workerlogs (`sudo docker logs --since 10m authentik-server` / `authentik-worker` op media01) gaven de kern van de fout: een structured-log-regel met `"action": "policy_exception"`, `"binding": {"name": "Binding - #10 to Policy default-user-settings-authorization", ...}`, `"policy_uuid": "246cdcdb-4804-4d2a-be74-bcdb22f2e296"`, exception `AttributeError: 'AnonymousUser' object has no attribute 'group_attributes'`, bij `POST /api/v3/flows/executor/pp-enrollment/`, met onze eigen `prompt_data` (username/name/email) erbij.
2. Edit Binding van `pp-enrollment-invitation` (Order 10) volledig bekeken (tot onderaan): geen apart "Policies"-veld aanwezig op een Stage Binding zelf. Dus niet hier gekoppeld.
3. Tabblad "Policy / Group / User Bindings" van de flow `pp-enrollment` zelf: "No Policies bound." - ook hier niet gekoppeld.
4. Customization > Policies: alle standaardpolicies (ook volledig ongerelateerde) tonen een badge "Assigned to 2 object(s)." - dit bleek geen betrouwbaar of aanklikbaar gebruikscijfer (aanklikken selecteert enkel de rij via de checkbox, geen uitklapfunctie). Niet op afgaan.
5. De policy `default-user-settings-authorization` zelf geopend (Expression Policy): code bevestigt dat ze `request.user.group_attributes(...)` aanroept om te controleren of een ingelogde gebruiker zijn eigen e-mail/naam/gebruikersnaam mag wijzigen - duidelijk geschreven voor de standaard `default-user-settings`-flow (iemand die al is ingelogd), niet voor een anonieme kandidaat tijdens enrollment. Dat verklaart de crash (AnonymousUser heeft geen `group_attributes`), maar nog niet waarom deze policy in onze flow terechtkomt.
6. Database-controle op media01 (`sudo docker exec authentik-db psql -U authentik -d authentik -c "..."`): policy-UUID bevestigd (`246cdcdb-4804-4d2a-be74-bcdb22f2e296`). Query `SELECT ... FROM authentik_policies_policybinding WHERE policy_id = '<uuid>'` gaf 0 rows - deze policy staat dus nergens in de generieke, gewone PolicyBinding-tabel van de hele installatie gekoppeld aan eender welk object. Tabelstructuur van `authentik_policies_policybinding`, `authentik_flows_flowstagebinding` en `authentik_flows_flow` is wel al opgevraagd en genoteerd (kolomnamen) voor het geval een vervolgquery nodig is.
7. Officiele Authentik-documentatie (pagina's "User write stage" en "Collect user attributes", goauthentik.io): geen van beide vermeldt `default-user-settings-authorization`, een autorisatiecontrole op username/name/email, of een AnonymousUser/group_attributes-waarschuwing bij een zelfgebouwde enrollmentflow met Prompt+User Write stage. Dus geen gedocumenteerd, verwacht gedrag.
8. GitHub-issues van goauthentik/authentik doorzocht op deze foutmelding en policynaam: niets rechtstreeks relevant gevonden (een onverwant issue over Plex-source-enrollment toont ook ooit een AnonymousUser-symptoom, maar in een andere context, geen toepasbare fix).

### Werkhypothese, nog niet bevestigd - dit is de volgende concrete stap

In dit project is al een keer eerder hetzelfde UI-gebrek vastgesteld: bij het aanmaken van `pp-enrollment-prompt` stond het veld "Fields" standaard met alle 17 bestaande Prompts voorgeselecteerd in plaats van leeg (moesten we manueel corrigeren). Vermoeden: de Prompt Stage zelf (`pp-enrollment-prompt`, via Edit Stage - niet de Stage Binding, niet de Flow) heeft waarschijnlijk een apart veld "Validation Policies", verderop in hetzelfde formulier, onder "Fields" - een stuk van het formulier dat we bij het aanmaken nooit volledig gezien hebben (net zoals bij het User Write Stage-formulier het "Group"-veld pas zichtbaar werd na doorscrollen). Als dat veld standaard iets voorselecteert, net zoals bij "Fields", zou dat verklaren waarom de policy meedraait zonder in de gewone PolicyBinding-tabel te staan (zo'n stage-specifiek veld gebruikt typisch een eigen, apart koppeltabel, geen generieke PolicyBinding-rij - vandaar 0 rows in de database hierboven).

Eerstvolgende actie (nog niet uitgevoerd):
1. Op de pc, in Chrome, als akadmin: Flows and Stages > Stages > `pp-enrollment-prompt` > Edit Stage (potloodicoon), helemaal naar onderen scrollen voorbij "Fields", en controleren of er een veld "Validation Policies" bestaat en wat erin staat.
2. Staat daar `default-user-settings-authorization` (of iets anders) voorgeselecteerd: leegmaken en Update klikken.
3. Daarna de registratietest herhalen (IAM-03): eerst controleren of `pp-test-enrollment-01` nog bestaat onder Directory > Invitations (Single use stond aan - mogelijk is de uitnodiging al verbruikt ondanks de crash; zo niet, een nieuwe testuitnodiging aanmaken, zelfde werkwijze als hierboven, link nooit in de chat plakken).
4. Ook controleren onder Directory > Users of er toch al een halve/kapotte gebruiker `pp-demo-candidate1` is aangemaakt ondanks de foutmelding - zo ja, beslissen (verwijderen voor een schone herhaling, of bewust laten staan als bewijs) voor opnieuw te testen.
5. Pas als de registratie echt lukt: verder met de rest van 020.4 (IAM-04: ongeldige/verlopen/hergebruikte uitnodiging geweigerd; IAM-05: pending-account heeft nog geen toegang) en 020.5.

Nog te doen zodra 020 volledig is afgerond: decisions-log-vermelding over de echte oorzaak (nu nog niet vastgelegd, want nog niet bevestigd), `authentik-namen.md` aanvullen met de flow/stages/prompts/policy-naam en de testuitnodiging/testaccount, `docs/access/identity-access-matrix.md` en `docs/access/enrollment-lifecycle.md` aanmaken (zie STAPPENPLAN.md sectie 020), en een korte regel in `docs/operations/moeilijkheden.md` over deze moeilijkheid.

## Exacte volgende actie