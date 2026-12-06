# STATUS

Laatst bijgewerkt: 2026-12-06, door AI-chat die stap 011.4 (DNS-01) en stap 014 (backendisolatie, WEB-02) afrondde.
Dit bestand is de actuele waarheid. Bij twijfel: dit bestand en de rest van de repo kloppen, niet een aanname.

## Wat werkt en getest is

- **Proxmox / VM's**: edge01 (100), media01 (101), game01 (102) draaien, binnen resourcebudget. Zie `proxmox/vm-inventory.md`.
- **SSH**: sleutel-only op alle drie, negatieve test (`PubkeyAuthentication=no` → `Permission denied`) geslaagd op alle drie. → MGT-01 gedeeltelijk gedekt, SSH-deel van VPN-04 gedekt.
- **Docker**: Engine + Compose v2 op alle drie, reproduceerbaar via officiële apt-repo.
- **Tailscale**: alle drie VM's in het projecttailnet, juiste tags bevestigd (`tag:edge`/`tag:media`/`tag:game`), poortinventarissen voor/na gemaakt. ACL-policy met groepen/grants/tests **opgeslagen en de tests slagen** (bevestigd door student in Tailscale-console, 2026-12-04). Beide identiteiten (Google + GitHub) goedgekeurd als gebruiker.
- **Split DNS**: dnsmasq-lab + dnsmasq-ts op edge01 draaien, Tailscale Split DNS voor `pixelpeak.test` → `100.123.3.121` geconfigureerd. Getest met `dig`, ook getest vanaf een echte, losse tailnetclient (pc `bramlaptop`, Google-identiteit, 2026-12-06): DNS-01 geslaagd. Het lab-pad (10.20.27.171) is alleen vanaf edge01 zelf getest.
- **Traefik**: draait op edge01 (static + dynamic config gescheiden, file-provider, dashboard uit). Eén route werkend: `join.pixelpeak.test` → `http://10.20.27.172:8081` (join-page op media01), getest met Host-header curl: **200 OK**. Herbevestigd op 2026-12-06 (WEB-01): vanaf de pc bramlaptop, via echte DNS-lookup en Traefik, 200 OK.
- **Uitnodigingspagina**: gebouwd op media01 (nginx-container, aangepaste versie van de meegeleverde `index.html`, met deelnamevoorwaarden + duidelijke CTA toegevoegd). Inhoud voldoet aan eis 6.7 (geen formulierbackend/wachtwoorden/tokens/persoonsgegevens/database).
- **Backendisolatie media01:8081 (WEB-02)**: opgelost en getest op 2026-12-06, ook na herstart van media01. Alleen edge01 (10.20.27.171) bereikt poort 8081 (200 OK), de pc krijgt een timeout. Recept en bewijs: `docs/operations/installation-runbook.md` sectie 12, oorzaak in decisions-log #20.

## Open problemen (belangrijkste eerst)

1. **docs/access/reverse-proxy.md bestaat nog niet** (wel de echte Traefik-config in `edge01/traefik/`, maar geen narratief document met routes-overzicht en ontwerpkeuzes zoals de repo-structuur vraagt).
2. **Openstaande vragen aan de docent** (nog niet gesteld/beantwoord — zie hieronder). Tot een antwoord binnen is, werkt het project verder op basis van gedocumenteerde aannames.

## Openstaande vragen aan de docent (nog niet gesteld)

1. Mag dit project solo uitgevoerd worden, en met welke scope (volledige opdracht of verminderd)?
2. Wat is de deadline?
3. Moet de buitenste Proxmox-VM (adres `.170`) ook binnen het groepsblok vallen, of volstaat het bestaande beheeradres `.8`?
4. Welke versie van de Jellyfin SSO/OIDC-plugin is goedgekeurd voor gebruik?
5. Welk labsubnet of welke testclient geldt precies als "publiek"/Guest/Staff voor de uitnodigingspagina en de zones-matrix?
6. Is er een gelicentieerde Minecraft-client beschikbaar bij de student, of moet een alternatief/protocoltest afgesproken worden met de docent?
7. Is, indien nodig, een zwaardere wereldkaartrenderer toegestaan (vereist vooraf goedkeuring volgens de opdracht)?

## Recente beslissingen (zie `docs/architecture/decisions/decisions-log.md` voor het volledige logboek)

- #16: Split DNS via twee aparte dnsmasq-instanties (labadres + tailscale0), niet één.
- #17: Traefik-entrypoints op `0.0.0.0` (geen aparte lokaal/tailscale-entrypoints nodig).
- #18: Traefik Docker-provider uitgeschakeld (API-versiefout, niet nodig — alle backends zijn extern).
- #19: Backendisolatie via `DOCKER-USER` + `-m conntrack --ctorigdstport` i.p.v. `--dport` (aangevuld met `--ctdir ORIGINAL`, zie #20).
- #20: de DROP-regel krijgt `--ctdir ORIGINAL`, omdat de eerste versie ook de antwoordpakketten van de container blokkeerde (zie decisions-log #20).

## Exacte volgende actie

Stap 013.5: `docs/access/reverse-proxy.md` aanmaken (overzicht van alle Traefik-routes, static vs dynamic config, ontwerpkeuze #17 en #18). Lees daarvoor `edge01/traefik/traefik.yml`, `edge01/traefik/dynamic.yml` en decisions-log #17/#18. Dat sluit stap 013 af; daarna is stap 015 (Minecraft-server op game01) het volgende nummer.
