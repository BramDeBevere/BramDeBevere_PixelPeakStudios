# Tailscale-beleid

## Identiteiten
| Identiteit | Rol in tailnet | Testrol |
|---|---|---|
| bram.de.bevere@gmail.com (Google) | Owner, beheerder | gewone tailnetgebruiker (geen Minecraft-groep) |
| BramDeBevere@github | Admin, reservebeheerder | lid van group:minecraft-players |

Beide identiteiten zijn van dezelfde student (solo-project); eerlijk zo gedocumenteerd.
Geen gedeelde accounts, elk teamlid/elke rol een eigen identiteit.

## Tags (horen bij nodes, niet bij gebruikers)
`tag:edge` (edge01), `tag:media` (media01), `tag:game` (game01). Owner van alle tags: `autogroup:admin`.
Geen subnetrouter, geen geadverteerde routes, geen exit node op geen van de drie nodes.

## ACL / grants (opgeslagen, tests slagen - bevestigd door student 2026-12-04)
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
			"src":    "bram.de.bevere@gmail.com",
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

Getest vanaf een echte, aparte tailnetclient (DNS-01, 2026-12-06):
- Device: pc `bramlaptop` (Windows 11, Tailscale 1.102.4, tailscale-IP 100.110.149.107), gerouteerd subnet (bronadres 10.21.2.100), dus niet edge01 zelf.
- Identiteit: bram.de.bevere@gmail.com (Google, testrol gewone tailnetgebruiker), projecttailnet `tailadf91f.ts.net`. `tailscale status` toonde enkel edge01, zoals de policy voorschrijft.
- Commando (PowerShell): `Resolve-DnsName <naam>.pixelpeak.test -DnsOnly -Type A`, eenmaal met `-Server 100.123.3.121` (nameserver rechtstreeks) en eenmaal zonder `-Server` (Windows-resolver, bewijst dat Split DNS naar de client gepusht wordt).

| Naam | met -Server 100.123.3.121 | via systeemresolver |
|---|---|---|
| jellyfin.pixelpeak.test | 100.123.3.121 | 100.123.3.121 |
| map.pixelpeak.test | 100.123.3.121 | 100.123.3.121 |

Resultaat DNS-01: PASS. Het lab-pad (`dnsmasq-lab`, 10.20.27.171) is alleen getest vanaf edge01 zelf.
