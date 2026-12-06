# STATUS

Laatst bijgewerkt: 2026-12-06, door AI-chat die stap 011.4 (DNS-01 vanaf een echte tailnetclient) afrondde. Stap 014 (backendisolatie) staat nog open, zie hieronder.
Dit bestand is de actuele waarheid. Bij twijfel: dit bestand en de rest van de repo kloppen, niet een aanname.

## Wat werkt en getest is

- **Proxmox / VM's**: edge01 (100), media01 (101), game01 (102) draaien, binnen resourcebudget. Zie `proxmox/vm-inventory.md`.
- **SSH**: sleutel-only op alle drie, negatieve test (`PubkeyAuthentication=no` → `Permission denied`) geslaagd op alle drie. → MGT-01 gedeeltelijk gedekt, SSH-deel van VPN-04 gedekt.
- **Docker**: Engine + Compose v2 op alle drie, reproduceerbaar via officiële apt-repo.
- **Tailscale**: alle drie VM's in het projecttailnet, juiste tags bevestigd (`tag:edge`/`tag:media`/`tag:game`), poortinventarissen voor/na gemaakt. ACL-policy met groepen/grants/tests **opgeslagen en de tests slagen** (bevestigd door student in Tailscale-console, 2026-12-04). Beide identiteiten (Google + GitHub) goedgekeurd als gebruiker.
- **Split DNS**: dnsmasq-lab + dnsmasq-ts op edge01 draaien, Tailscale Split DNS voor `pixelpeak.test` → `100.123.3.121` geconfigureerd. Getest met `dig`, ook getest vanaf een echte, losse tailnetclient (pc `bramlaptop`, Google-identiteit, 2026-12-06): DNS-01 geslaagd. Het lab-pad (10.20.27.171) is alleen vanaf edge01 zelf getest.
- **Traefik**: draait op edge01 (static + dynamic config gescheiden, file-provider, dashboard uit). Eén route werkend: `join.pixelpeak.test` → `http://10.20.27.172:8081` (join-page op media01), getest met Host-header curl: **200 OK** (vóór de firewallregel hieronder werd toegevoegd — moet na het oplossen van het openstaande probleem herbevestigd worden).
- **Uitnodigingspagina**: gebouwd op media01 (nginx-container, aangepaste versie van de meegeleverde `index.html`, met deelnamevoorwaarden + duidelijke CTA toegevoegd). Inhoud voldoet aan eis 6.7 (geen formulierbackend/wachtwoorden/tokens/persoonsgegevens/database).

## Open problemen (belangrijkste eerst)

1. **KRITIEK — backendisolatie media01:8081 is kapot (stap 014).** Doel: alleen `edge01` (10.20.27.171) mag poort 8081 op `media01` bereiken (test WEB-02). Eerste poging met `iptables -I DOCKER-USER -p tcp --dport 8081 ...` werkte niet (Docker doet DNAT vóór die keten ziet, dus de zichtbare poort was al 80, niet 8081). Fix met `-m conntrack --ctorigdstport 8081` toegepast; de `RETURN`-regel voor bron `10.20.27.171` **matcht wel** (teller loopt op als edge01 verbindt), maar de verbinding **timet toch uit**, ook vanaf edge01 zelf. Oorzaak nog niet gevonden. Een `tcpdump`-diagnose stond klaar maar is nog niet uitgevoerd. **Dit is de eerstvolgende concrete actie, zie STAPPENPLAN.md stap 014.**
   - Gevolg: zolang dit niet is opgelost, is ook niet zeker of de Traefik-route naar join-page nog werkt (Traefik draait op edge01, dus zijn verkeer naar media01:8081 loopt tegen dezelfde regel aan).
2. **docs/access/reverse-proxy.md bestaat nog niet** (wel de echte Traefik-config in `edge01/traefik/`, maar geen narratief document met routes-overzicht en ontwerpkeuzes zoals de repo-structuur vraagt).
3. **Openstaande vragen aan de docent** (nog niet gesteld/beantwoord — zie hieronder). Tot een antwoord binnen is, werkt het project verder op basis van gedocumenteerde aannames.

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
- #19: Backendisolatie via `DOCKER-USER` + `-m conntrack --ctorigdstport` i.p.v. `--dport` (nog niet volledig werkend, zie open problemen).

## Exacte volgende actie

Opmerking (2026-12-06): stap 011 is afgerond. Stap 013.4 hangt af van 014 (WEB-02 eerst oplossen); 013.5 (reverse-proxy.md) hangt daar niet van af.

Diagnose van het backendisolatie-probleem (stap 014.4 in STAPPENPLAN.md). Eerst dit uitvoeren:

**Uitvoeren op: `media01`, IP `10.20.27.172`** (prompt `bram@media01:~$`) — start dit *voordat* de volgende test vanaf edge01:
```bash
sudo timeout 10 tcpdump -ni any port 8081 -c 20
```

**Terwijl dat loopt, uitvoeren op: `edge01`, IP `10.20.27.171`** (prompt `bram@edge01:~$`):
```bash
curl -sI --max-time 3 http://10.20.27.172:8081/
```

**Daarna op `media01`** (prompt `bram@media01:~$`):
```bash
sudo iptables -L FORWARD -n -v --line-numbers | head -10
sudo iptables -V
```

Analyseer de tcpdump-uitvoer: komt het SYN-pakket van `10.20.27.171` binnen op media01? Komt er een SYN-ACK terug? Zo nee bij het eerste: pakket bereikt media01 niet (routing/Tailscale-firewall-probleem op edge01 zelf, niet media01). Zo ja maar geen antwoord: iets op media01 zelf (iptables-backend nft vs legacy, FORWARD-default-policy, of de container zelf) blokkeert alsnog.
