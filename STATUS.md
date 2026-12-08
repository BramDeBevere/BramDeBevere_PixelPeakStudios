# STATUS

Laatst bijgewerkt: 2026-12-08, door AI-chat die stap 017 (wereldkaart op game01) afrondde. Eerder op 2026-12-07: stap 016, stap 015 en stap 013. Op 2026-12-06: stap 011.4 en stap 014.
Dit bestand is de actuele waarheid. Bij twijfel: dit bestand en de rest van de repo kloppen, niet een aanname.

## Wat werkt en getest is

- **Proxmox / VM's**: edge01 (100), media01 (101), game01 (102) draaien, binnen resourcebudget. Zie `proxmox/vm-inventory.md`.
- **SSH**: sleutel-only op alle drie, negatieve test (`PubkeyAuthentication=no` → `Permission denied`) geslaagd op alle drie. → MGT-01 gedeeltelijk gedekt, SSH-deel van VPN-04 gedekt.
- **Docker**: Engine + Compose v2 op alle drie, reproduceerbaar via officiële apt-repo.
- **Tailscale**: alle drie VM's in het projecttailnet, juiste tags bevestigd (`tag:edge`/`tag:media`/`tag:game`), poortinventarissen voor/na gemaakt. ACL-policy met groepen/grants/tests **opgeslagen en de tests slagen** (bevestigd door student in Tailscale-console, 2026-12-04). Beide identiteiten (Google + GitHub) goedgekeurd als gebruiker.
- **Split DNS**: dnsmasq-lab + dnsmasq-ts op edge01 draaien, Tailscale Split DNS voor `pixelpeak.test` → `100.123.3.121` geconfigureerd. Getest met `dig`, ook getest vanaf een echte, losse tailnetclient (pc `bramlaptop`, Google-identiteit, 2026-12-06): DNS-01 geslaagd. Het lab-pad (10.20.27.171) is alleen vanaf edge01 zelf getest.
- **Traefik**: draait op edge01 (static + dynamic config gescheiden, file-provider, dashboard uit). Eén route werkend: `join.pixelpeak.test` → `http://10.20.27.172:8081` (join-page op media01), getest met Host-header curl: **200 OK**. Herbevestigd op 2026-12-06 (WEB-01): vanaf de pc bramlaptop, via echte DNS-lookup en Traefik, 200 OK.
- **Minecraft-server (game01)**: draait (itzg/minecraft-server:2026.9.2, vanilla 26.1.2, Java 25), limieten en whitelist actief, wereld overleeft herstart, `game.pixelpeak.test` via Split DNS. Getest op 2026-12-07: labpad, VPN-02, VPN-03, MC-01 (join met gelicentieerde client, spelersnaam Bram383383) en RCON dicht vanaf de pc. Bewijs: `docs/operations/installation-runbook.md` sectie 13. Poort 25565 staat bewust op alle interfaces (decisions-log #22). Extra testnode `bramlaptop-1` (GitHub-identiteit) in het tailnet laten staan.
- **Wereldkaart (stap 017)**: eenmalig Python-script (game01/world-map/generate_map.py) genereert een statische PNG van de effectief verkende zone (WORLD_SURFACE-heightmap, 137 chunks, 192x192 px, 24 KB). Webcontainer nginx:1.27-alpine (256 MB limiet) enkel op het labadres van game01 (10.20.27.173:8082). Traefik-route map.pixelpeak.test toegevoegd (200 OK, labpad), join.pixelpeak.test regressiegetest (200 OK). Nog zonder forward auth (stap 025) en zonder backendisolatie (stap 018).
- **Poortcontrole game01 (stap 016)**: volledige poortinventaris (baseline -> docker -> tailscale -> minecraft) nagelopen, elke nieuwe poort verklaard, geen onverwachte poorten. RCON (25575) bevestigd dicht op drie manieren (server zelf, labpad vanaf edge01, labpad vanaf de pc). SEC-01/SEC-02 getest: enkel 22 (sleutel-only) en 25565 (bewust, #22/#26) bereikbaar via het labpad, verder niets. Bewijs: docs/operations/installation-runbook.md sectie 14.
- **Reverse-proxydocument**: `docs/access/reverse-proxy.md` bestaat (commit 0f5fb7b, 2026-12-07). De live config op edge01 is gecontroleerd en identiek aan `edge01/traefik/` in de repo. Nog niet gedaan in Traefik (staat eerlijk in sectie 6 van dat document): security headers, TLS op websecure, forward auth.
- **Uitnodigingspagina**: gebouwd op media01 (nginx-container, aangepaste versie van de meegeleverde `index.html`, met deelnamevoorwaarden + duidelijke CTA toegevoegd). Inhoud voldoet aan eis 6.7 (geen formulierbackend/wachtwoorden/tokens/persoonsgegevens/database).
- **Backendisolatie media01:8081 (WEB-02)**: opgelost en getest op 2026-12-06, ook na herstart van media01. Alleen edge01 (10.20.27.171) bereikt poort 8081 (200 OK), de pc krijgt een timeout. Recept en bewijs: `docs/operations/installation-runbook.md` sectie 12, oorzaak in decisions-log #20.

## Open problemen (belangrijkste eerst)

1. **docs/network/zones-access-matrix.md (regel 44) is verouderd:** de tekst zegt dat WEB-02 nog niet correct werkt, terwijl het sinds 2026-12-06 opgelost en bewezen is (decisions-log #20). Corrigeren, uiterlijk voor stap 027.
2. **dnsmasq-lab en dnsmasq-ts botsen bij gelijktijdige (her)start** op hetzelfde pidbestand `/var/run/dnsmasq.pid`: de tweede instantie faalt een seconde en systemd start hem vanzelf opnieuw. Gezien op 2026-12-07, geen blijvende schade. Oplossing: een eigen `pid-file` per instantie in de twee conf-bestanden en services, nog niet gedaan.
3. **Openstaande vragen aan de docent** (nog niet gesteld/beantwoord — zie hieronder). Tot een antwoord binnen is, werkt het project verder op basis van gedocumenteerde aannames.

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

## Exacte volgende actie

Stap 018 (backendisolatie wereldkaart op game01: enkel edge01 mag de kaartbackendpoort 8082 bereiken, zelfde
DOCKER-USER-techniek als stap 014/016), te beginnen bij 018.1. Lees daarvoor de sectie van 018 in
STAPPENPLAN.md en `docs/operations/installation-runbook.md` sectie 12. Stappen 013, 015, 016 en 017 zijn
afgerond.
