# Tailscale-beleid

## Identiteiten
| Identiteit | Rol in tailnet | Testrol |
|---|---|---|
| beheerder@example.com (Google) | Owner, beheerder | gewone tailnetgebruiker (geen Minecraft-groep) |
| BramDeBevere@github | Admin, reservebeheerder | lid van group:minecraft-players |

Beide identiteiten zijn van mij omdat ik alleen werk. Mijn e-mailadres heb ik vervangen door `beheerder@example.com`.
Geen gedeelde accounts, elk teamlid/elke rol een eigen identiteit.

## Tags (horen bij nodes, niet bij gebruikers)
`tag:edge` (edge01), `tag:media` (media01), `tag:game` (game01). Owner van alle tags: `autogroup:admin`.
Geen subnetrouter, geen geadverteerde routes, geen exit node op geen van de drie nodes.

## ACL / grants (opgeslagen, tests slagen - bevestigd door mij)
Zie `docs/architecture/decisions/decisions-log.md` #12 voor de motivatie. Samengevat:
- alle tailnetleden (`autogroup:member`) -> `tag:edge` op tcp/80, tcp/443, tcp/53, udp/53 (DNS + Traefik; Authentik beslist verder over applicaties);
- `group:minecraft-players` (enkel `BramDeBevere@github`) -> `tag:game` op tcp/25565;
- geen `ssh`-blok (geen Tailscale SSH, zie decision #7);
- `tests`-blok met positieve/negatieve policytests, automatisch gecontroleerd bij elke save.

Volledige policy-JSON (HuJSON, zoals opgeslagen in de Tailscale-console):

```
{
	// Alleen deze identiteit mag Minecraft via Tailscale bereiken
	"groups": {
		"group:minecraft-players": ["BramDeBevere@github"],
	},

	// Tags voor de drie VM-nodes; alleen beheerders mogen ze toekennen
	"tagOwners": {
		"tag:edge":  ["autogroup:admin"],
		"tag:media": ["autogroup:admin"],
		"tag:game":  ["autogroup:admin"],
	},

	// Deny by omission: alleen wat hier staat is toegestaan
	"grants": [
		{
			"src": ["autogroup:member"],
			"dst": ["tag:edge"],
			"ip":  ["tcp:80", "tcp:443", "tcp:53", "udp:53"],
		},
		{
			"src": ["group:minecraft-players"],
			"dst": ["tag:game"],
			"ip":  ["tcp:25565"],
		},
	],

	// Positieve en negatieve policytests, bij elke save automatisch gecontroleerd
	"tests": [
		{
			"src":    "beheerder@example.com",
			"accept": ["tag:edge:443", "tag:edge:53"],
			"deny":   ["tag:game:25565", "tag:game:22", "tag:media:8096"],
		},
		{
			"src":    "BramDeBevere@github",
			"accept": ["tag:edge:443", "tag:game:25565"],
			"deny":   ["tag:game:22", "tag:media:8096"],
		},
	],
}
```

## Split DNS
Nameserver `100.123.3.121` (Tailscale-adres van edge01), **Restrict to domain**: `pixelpeak.test`, niet gebruikt met exit node.
Tailnetgebruikers die `*.pixelpeak.test` opzoeken, krijgen dit adres terug (bediend door de `dnsmasq-ts`-instantie op edge01, interface `tailscale0`).
Naast MagicDNS (`tailadf91f.ts.net`, nameserver `100.100.100.100`), dus twee aparte DNS-regels naast elkaar.

Voor lokale labclients (zonder Tailscale) bestaat geen controle over de labo-DNS-server (10.20.0.1, beheerd door de docent);
die resolven `*.pixelpeak.test` via een eigen `dnsmasq-lab`-instantie op edge01 (labadres 10.20.27.171), te testen met
`dig @10.20.27.171 <naam>.pixelpeak.test` of door de testclient een hosts-bestandregel te geven.

Getest (DNS-01, rechtstreeks op edge01, 2026-12-04):
| Naam | @10.20.27.171 | @100.123.3.121 |
|---|---|---|
| jellyfin.pixelpeak.test | 10.20.27.171 | 100.123.3.121 |
| map.pixelpeak.test | 10.20.27.171 | 100.123.3.121 |
| game.pixelpeak.test | 10.20.27.173 | 100.68.78.106 |

Getest vanaf een echte, aparte tailnetclient (DNS-01, 2026-12-06):
- Device: pc `bramlaptop` (Windows 11, Tailscale 1.102.4, tailscale-IP 100.110.149.107), gerouteerd subnet (bronadres 10.21.2.100), dus niet edge01 zelf.
- Identiteit: beheerder@example.com (Google, testrol gewone tailnetgebruiker), projecttailnet `tailadf91f.ts.net`. `tailscale status` toonde enkel edge01, zoals de policy voorschrijft.
- Commando (PowerShell): `Resolve-DnsName <naam>.pixelpeak.test -DnsOnly -Type A`, eenmaal met `-Server 100.123.3.121` (nameserver rechtstreeks) en eenmaal zonder `-Server` (Windows-resolver, bewijst dat Split DNS naar de client gepusht wordt).

| Naam | met -Server 100.123.3.121 | via systeemresolver |
|---|---|---|
| jellyfin.pixelpeak.test | 100.123.3.121 | 100.123.3.121 |
| map.pixelpeak.test | 100.123.3.121 | 100.123.3.121 |

Resultaat DNS-01: PASS. Het lab-pad (`dnsmasq-lab`, 10.20.27.171) is alleen getest vanaf edge01 zelf.

## Testprofielen op de beheerpc (VPN-02 en VPN-03, getest 2026-12-07)

De twee identiteiten uit de tabel bovenaan zijn van mij en draaien als twee Tailscale-profielen op dezelfde pc (`bramlaptop`). De profiel-ID's uit `tailscale switch --list` zijn lokaal en verschillen per installatie.

| Profiel | Tailnet | Account | Node en Tailscale-IP | Gebruik |
|---|---|---|---|---|
| 3eeb | beheerder@example.com | beheerder@example.com | bramlaptop, 100.110.149.107 | gewone tailnetgebruiker (VPN-03, negatieve test) |
| 2270 | beheerder@example.com | BramDeBevere@github | bramlaptop-1, 100.80.23.120 | Minecraft-speler (VPN-02, positieve test) |
| 805e | bramdebevere.github | BramDeBevere@github | (oud tailnet) | niet gebruiken, zie decisions-log #10 |

Wisselen (PowerShell op de pc): `tailscale switch <ID>`, daarna `tailscale status`. Bij het wisselen kan een melding "Failed to set the network category to private" verschijnen; die is onschuldig (gezien op 2026-12-07).

Een nieuw profiel voor de GitHub-identiteit in het projecttailnet aanmaken: `tailscale login`, in de browser met GitHub inloggen, op de pagina "Select a tailnet" het tailnet `beheerder@example.com` kiezen en op Connect klikken. Wie die keuze mist, belandt in het oude tailnet `bramdebevere.github` (gebeurde tweemaal). Controle: `tailscale status` moet `edge01` en `game01` tonen. Staan er andere machines, dan is het oude tailnet actief en keer je terug met `tailscale switch 3eeb`. Deel de login-URL nooit.

Resultaten (alle commando's in PowerShell op de pc):

| Test | Profiel | Commando | Resultaat |
|---|---|---|---|
| VPN-02 | 2270 (GitHub) | `Find-NetRoute -RemoteIPAddress 100.68.78.106` | InterfaceAlias Tailscale, prefix 100.68.78.106/32 |
| VPN-02 | 2270 (GitHub) | `Test-NetConnection 100.68.78.106 -Port 25565` | TcpTestSucceeded True |
| VPN-02 | 2270 (GitHub) | `Test-NetConnection 100.68.78.106 -Port 22` | False (SSH blijft dicht voor deze groep) |
| VPN-02 | 2270 (GitHub) | `Resolve-DnsName game.pixelpeak.test -DnsOnly -Type A` | 100.68.78.106 |
| VPN-03 | 3eeb (Google) | `tailscale status` | enkel edge01, game01 niet zichtbaar |
| VPN-03 | 3eeb (Google) | `Find-NetRoute -RemoteIPAddress 100.68.78.106` | Wi-Fi, prefix 0.0.0.0/0 (geen Tailscale-route) |
| VPN-03 | 3eeb (Google) | `Test-NetConnection game.pixelpeak.test -Port 25565` | RemoteAddress 100.68.78.106, TcpTestSucceeded False |

Opmerkingen:
- `game.pixelpeak.test` heeft een eigen `address=`-regel in beide dnsmasq-configs en wijst dus naar game01 in plaats van naar edge01 (decisions-log #24).
- `tailscale status` toont bij het Google-profiel een naamloze peer (offline, zonder IP). Gecontroleerd met `tailscale status --json`: lege hostnaam, geen IP, niet online, dus niet game01.
- De pc bereikt het lab via een WireGuard-tunnel (adapter `wt0`, route 10.20.0.0/16, tunneladres 100.78.127.227). Dat adres is geen Tailscale-adres: `Find-NetRoute` naar 10.20.x.x toont dus `wt0`, niet `Tailscale`.
- Laat de node `bramlaptop-1` staan: hij is nodig om VPN-02 te herhalen.

## Offboarding-test stap 021.2 (2026-12-09 tot 2026-12-10)

Voor het bewijs dat de Tailscale-groep apart wordt ingetrokken is `BramDeBevere@github` tijdelijk uit `group:minecraft-players` gehaald (policy opgeslagen om 22:50, de test van die identiteit tijdelijk omgekeerd: tag:game:25565 van accept naar deny, anders weigert de console het opslaan). Gevolg voor profiel 2270: `game01` verdween uit `tailscale status` en poort 25565 gaf False. Daarna is de oorspronkelijke policy teruggezet (hierboven) en was `game01` weer bereikbaar (True via Tailscale). Details: `docs/operations/installation-runbook.md` sectie 22, beslissing #38.

## Opruimen na de opdracht (eis 6.4)

Dit is het plan. Het is nog niet uitgevoerd.

1. **Tijdelijke rechten:** `BramDeBevere@github` uit `group:minecraft-players` halen (Access controls) en de policytest mee aanpassen.
2. **VM-nodes:** op edge01, media01 en game01 `sudo tailscale logout`, daarna de nodes verwijderen onder Machines.
3. **Testtoestellen:** `bramlaptop` en `bramlaptop-1` verwijderen onder Machines.
4. **Split DNS:** de nameserver voor `pixelpeak.test` verwijderen onder DNS.
5. **Policy en gebruikers:** groep, tags en grants verwijderen en de reservebeheerder verwijderen onder Users.
6. **Controle:** Machines toont geen projectnodes meer.

## Padanalyse

Gemeten op 2026-12-31 van thuis met profiel 2270 (`bramlaptop-1`), met `tailscale status`, `tailscale ping` en `tailscale netcheck`. Ik heb geen pad geforceerd.

| Bestemming | Pad | Tijd |
|---|---|---|
| `edge01` | direct (UDP) | 15 ms |
| `game01` | relay via DERP Amsterdam, 10 pings | 18 tot 35 ms |

Er was geen peer relay. Waarom `game01` geen directe verbinding kreeg heb ik niet onderzocht. `tailscale status` toonde enkel `edge01` en `game01`, zoals de policy voorschrijft. `netcheck` gaf UDP beschikbaar en `MappingVariesByDestIP: false`.

## Zichtbaarheid

Wie ziet wat wanneer ik van thuis via Tailscale verbind:

| Wie | Ziet wel | Ziet niet |
|---|---|---|
| Lokaal netwerk (thuis) | publieke IP-adressen van de andere kant of de relay, poorten, hoeveelheid verkeer en tijdstippen | de inhoud, tailnetadressen en opgevraagde diensten |
| ISP | hetzelfde als het lokale netwerk | de inhoud en opgevraagde diensten |
| Tailscale (controleserver) | accounts, namen van toestellen, tags, adressen en de policy | de inhoud van het verkeer |
| DERP-relay | adressen van beide kanten, publieke sleutels van de toestellen, hoeveelheid en tijdstippen | de inhoud, want die is versleuteld met WireGuard |
| Bestemming (`edge01` of `game01`) | mijn tailnetadres en de volledige inhoud, zoals de opgevraagde pagina of de spelersnaam | mijn andere verkeer |

Op het labpad zonder Tailscale zijn de HTTP-routes niet versleuteld. Iemand op het labnetwerk kan die inhoud dus lezen.
