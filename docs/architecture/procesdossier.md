# Procesdossier PixelPeak Studios

Solo gebouwd door Bram De Bevere. Dit dossier volgt eis 9.1. Het architectuurschema staat in `overview.md`, de details in `../operations/installation-runbook.md` ("runbook"). Met `#n` wordt een rij uit `decisions/decisions-log.md` bedoeld, met test-ID's de matrix in `../testing/acceptance-tests.md`.

## 1. Chronologische bouwvolgorde per laag

De eerste commit is van 2026-12-04. VM-werk van voor die commit is achteraf gedocumenteerd, de commits tonen daar dus niet het bouwmoment.

### 1.1 VM's en basis (stappen 002-005, t.e.m. 4 december)

Drie Debian 13-VM's (edge01, media01, game01) binnen het resourcebudget, met vaste adressen, SSH met sleutels en Docker uit de officiële apt-repository.

- Keuzes: #1-#9.
- Commits: `12b918d`, `ac2fd05`, `d6f9c05`, `0cfc64f`.
- Klaar toen: de toegewezen resources binnen het budget bleven en SSH zonder sleutel geweigerd werd. Tests: PVE-01, MGT-01.

### 1.2 Netwerk en VPN (stappen 006-011, 4-6 december)

Eerst een apart tailnet met tags en een policy, daarna de zonematrix en Split DNS met twee dnsmasq-instanties.

- Keuzes: #10-#13, #16.
- Commits: `9363a89`, `e44153f`, `3ddfee7`.
- Klaar toen: de ingebouwde policytests slaagden en een echte tailnetclient de namen kon opzoeken. Tests: DNS-01, VPN-01 t.e.m. VPN-04 (deels pas later uitgevoerd).

### 1.3 Reverse proxy en publieke pagina (stappen 012-014, 4-7 december)

Traefik op edge01 met de file-provider, de uitnodigingspagina op media01 als eerste route, daarna de afscherming van de backendpoort.

- Keuzes: #17-#20.
- Commits: `b53b98c`, `1f6310a`, `0f5fb7b`, `4287409`.
- Klaar toen: de pagina via Traefik 200 gaf en rechtstreeks enkel vanaf edge01 bereikbaar was, ook na een herstart. Tests: WEB-01, WEB-02.

### 1.4 Minecraft en wereldkaart (stappen 015-018, 7-8 december)

Minecraft met whitelist en zonder RCON, daarna een statische wereldkaart met een eigen script en dezelfde backendafscherming.

- Keuzes: #21-#29.
- Commits: `01fc6f5`, `11439ba`, `69ff96b`, `933bd61`, `003d49c`.
- Klaar toen: de speler kon joinen, de poorten verklaard waren en poort 8082 enkel voor edge01 openstond. Tests: MC-01, VPN-02, VPN-03.

### 1.5 Identity (stappen 019-021, 8-10 december)

Authentik met PostgreSQL in aparte Docker-netwerken, daarna groepen, testidentiteiten, enrollment, audit, offboarding en sessies.

- Keuzes: #30-#39.
- Commits: `7db7346`, `a4f1ba1`, `b80869c`, `cfe1a25`, `9c7d891`, `1032db8`, `a0f5317`, `4bb8715`, `6f53d53`, `ca8fb1e`.
- Klaar toen: de containers healthy waren, een uitnodiging een inactief account zonder rechten gaf en ongeldige uitnodigingen geweigerd werden. Tests: IAM-03, IAM-04, IAM-05, IAM-06.

### 1.6 Applicaties achter identity (stappen 022-025, 10-22 december)

Jellyfin eerst zonder login-koppeling, dan de adminapp-container, dan Jellyfin via OIDC, daarna forward auth met TOTP op de adminapp en forward auth op de kaart.

- Keuzes: #40-#48.
- Commits: `eac3ed3`, `d33ccde`, `e4eb1de`, `dc2cb48`, `9b26403`, `0d8bf96`, `1f018e9`, `121fd38`, `f196404`, `16b3b55`, `9db5158`, `f2707be`, `691bd11`, `3c33883`, `754d802`, `dfb0a2f`, `4cdb5dd`.
- Klaar toen: per dienst een toegelaten en een geweigerde gebruiker getest waren en de backend niet te omzeilen was. Tests: JEL-01, JEL-02, IAM-01, IAM-02, MAP-01 t.e.m. MAP-03, PRX-02.

### 1.7 Tests en afronding (stappen 026-030, 22-27 december)

Uitvaltest, testmatrix, incidentrapport, risicoregister en architectuurschema.

- Keuzes: #49-#51.
- Commits: `db6677a`, `965631f`, `d0fa7ae`, `fd00f06`, `d8bff58`, `2b07ee2`, `5ca0b30`, `96bbce4`, `c5f5ee7`, `de43689`.
- Resultaat: 27 tests PASS en 1 FAIL. SEC-01 faalt omdat de Proxmox-host voor gasten bereikbaar is (#51, issue T-01). Test: FAIL-01 voor de uitval van Authentik.

## 2. Problemen, mislukte pogingen en bijsturingen

De volledige lijst staat in `../operations/moeilijkheden.md`. Hieronder staat wat technisch het meeste verschil maakte.

### 2.1 Backendisolatie (stap 014)

De eerste firewallregel op poort 8081 matchte niet, omdat Docker de poort al vertaalt (DNAT) voor de DOCKER-USER-keten. De tweede poging met `--ctorigdstport` blokkeerde ook de antwoorden aan edge01. Met `--ctdir ORIGINAL` op de DROP-regel was dat opgelost. Sindsdien testen we elke afscherming met een toegelaten en een geweigerde bron (#19, #20, `../operations/incident-report.md`). Het patroon is hergebruikt voor de poorten 8082, 8083 en 8096.

### 2.2 Identity en login

| Probleem | Oorzaak en bijsturing | Verwijzing |
|---|---|---|
| Eerste testregistratie crashte | 15 voorgeselecteerde policies in de Prompt Stage; selectie leeggemaakt | #35, runbook 19 |
| Jellyfin-login gaf `HTTPS required` | De plugin weigert een http-endpoint; TLS met een eigen CA voor `auth.pixelpeak.test` | #44, runbook 28 |
| Nieuwe SSO-gebruiker zag geen bibliotheek | De plugin gaf geen maprechten; map aangevinkt en gebruiker opnieuw aangemaakt | runbook 28 |
| Outpost stuurde door naar `localhost:9000` | `authentik_host` aangepast, via een directe SQL-update | #46, runbook 33 |

De SQL-update voor de outpost is een omweg buiten de webinterface om en blijft een aandachtspunt.

### 2.3 Tests die iets anders bewezen dan gedacht

- **Offboarding (stap 021.2):** een mislukte join leek op de whitelist, maar het Tailscale-pad was dicht. De whitelist is daarna apart getest via het labadres.
- **Direct play (stap 022.4):** de controle op ffmpeg gaf `0` omdat `ps` niet in de image zat. Opnieuw gecontroleerd met `pgrep` op de VM.
- **Proxmox als gast (stap 027):** de host leek bereikbaar als Staff omdat de labtunnel nog aan stond. Opnieuw getest zonder tunnel.

De les: controleer eerst of de testopstelling en het testcommando kloppen voor je de uitvoer als bewijs gebruikt.

### 2.4 Werkwijze

Een PowerShell-script maakte zeven bestanden leeg (een eigen functie `Rd` botste met een alias) en `Get-Content` zonder encoding verknoeide accenten. Hersteld via Git (commit `929204e`). Daarna gelden vaste regels voor bestandswijzigingen (`START.md` sectie 3).

### 2.5 Wat niet opgelost is

- SEC-01 staat op FAIL: de Proxmox-host is voor gasten bereikbaar (#51).
- Een lopende Jellyfin-sessie blijft werken na deactivatie in Authentik (runbook 31). Het intrekken via het Dashboard is niet getest.
- Via Traefik ziet Jellyfin het adres van edge01 in plaats van dat van de client, wat de audit beperkt.

## 3. Reflectie

- **Proxmox-toegang vroeger regelen.** SEC-01 staat op FAIL omdat de host voor gasten bereikbaar is en de docent die beheert. Ik zou dat aan het begin vragen in plaats van bij het testen.
- **Firewallregels meteen in beide richtingen testen.** Bij poort 8081 liep de teller op terwijl de verbinding toch niet werkte. Ik zou direct een toegelaten en een geweigerde bron testen en de ruwe diagnose-uitvoer bewaren.
- **TLS vanaf het begin plannen.** De Jellyfin-plugin bleek HTTPS te eisen, waardoor ik midden in de koppeling een eigen CA moest opzetten. De andere webroutes gebruiken nog HTTP.
- **Live configuratie vaker met de repo vergelijken.** De Traefik-compose op edge01 week af van de versie in Git, en dat merkte ik pas later.

## 4. Belangrijkste ontwerpkeuzes

| Keuze | Waarom | Beslissing |
|---|---|---|
| Apart projecttailnet | Het oude tailnet liet alles toe en bevatte andere machines | #10 |
| Twee dnsmasq-instanties | Lab- en tailnetclients moeten voor dezelfde naam een ander adres krijgen | #16 |
| Traefik enkel met de file-provider | Alle backends staan op andere VM's en de Docker-provider gaf een API-fout | #18 |
| Backends enkel bereikbaar vanaf edge01 | Anders kan een client Traefik en de logincontrole omzeilen | #19, #20 |
| Minecraft zonder Traefik | Het is een eigen TCP-protocol; toegang loopt via Tailscale-policy en whitelist | #26 |
| Statische wereldkaart met eigen script | Geen serverplugin en geen continu renderproces nodig | #27 |
| Forward auth via de ingebouwde outpost | Geen extra outpostcontainer | #46 |
| TOTP enkel op de adminapp | Extra stap voor de dienst met beheerrechten | #47 |

## 5. Gebruikte bronnen

| Bron | Waarvoor |
|---|---|
| Opdracht Ch11 (`opdracht/`) | Eisen en acceptatietests |
| AI-chatassistent | Stappen, commando's, foutzoeken en documentatie |
| Documentatie van Docker | Installatie, Compose en de DOCKER-USER-keten |
| Documentatie van Tailscale | Policy, tags en Split DNS |
| Documentatie van Traefik | Routes en forward auth |
| Documentatie en releasepagina van Authentik | Installatie, flows en versiekeuze |
| Jellyfin en de SSO-plugin op GitHub | OIDC-koppeling |
| Internet Archive | De testvideo |

## Slotvraag

*Waarom hebben de uitnodigingspagina, Jellyfin, de wereldkaart en Minecraft verschillende beveiligingslagen nodig, en hoe voorkom je dat registratie, VPN-toegang, een reverse proxy of een geslaagde login te veel vertrouwen geeft?*

Ze hebben een ander publiek en een ander protocol, dus ook een andere plaats waar de toegang wordt afgedwongen.

- **Uitnodigingspagina:** bedoeld om zonder login te lezen. Ze is statisch, verwerkt geen gegevens en de backend is enkel via Traefik (edge01) bereikbaar.
- **Jellyfin:** heeft eigen gebruikers en sessies. Het meldt aan via OIDC bij Authentik en enkel pp-media-users komt binnen.
- **Wereldkaart:** een statische site zonder eigen login. Traefik vraagt daarom eerst aan Authentik (forward auth) of de gebruiker in pp-map-viewers zit.
- **Minecraft:** geen webverkeer, dus Traefik en Authentik staan er niet voor. Extern moet je in de Tailscale-groep minecraft-players zitten, en op elk pad controleren online-mode en de whitelist de speler.

Geen enkele stap geeft op zichzelf alle rechten:

- **Registratie** kan enkel met een eenmalige uitnodiging en levert een inactief account in pp-pending-players op, zonder diensten. Een beheerder keurt goed.
- **VPN-toegang** bepaalt enkel wat je netwerkmatig bereikt. De webdiensten vragen daarna nog altijd een login (VPN-01, VPN-04).
- **De reverse proxy** stuurt door, maar maakt niemand betrouwbaar. De backends aanvaarden enkel edge01 en zelf meegestuurde identity-headers worden niet vertrouwd (IAM-02, MAP-03).
- **Een geslaagde login** is nog geen toestemming. Per applicatie telt de groep (JEL-02, MAP-02), en de adminapp vraagt ook TOTP (IAM-01).

Waar dit niet volledig sluit: een lopende Jellyfin-sessie blijft werken na deactivatie (T-05), de Proxmox-host is voor een gast bereikbaar (SEC-01) en alleen auth.pixelpeak.test gebruikt TLS. Op het labpad is Minecraft bewust zonder VPN bereikbaar.
