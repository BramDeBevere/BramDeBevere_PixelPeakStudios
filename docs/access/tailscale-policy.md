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

## ACL / grants (opgeslagen, tests slagen)
Zie `docs/architecture/decisions/decisions-log.md` #12 voor de motivatie. Samengevat:
- alle tailnetleden (`autogroup:member`) -> `tag:edge` op tcp/80, tcp/443, tcp/53, udp/53 (DNS + Traefik; Authentik beslist verder over applicaties);
- `group:minecraft-players` (enkel `BramDeBevere@github`) -> `tag:game` op tcp/25565;
- geen `ssh`-blok (geen Tailscale SSH, zie decision #7);
- `tests`-blok met positieve/negatieve policytests, automatisch gecontroleerd bij elke save.

## Split DNS
Nameserver `100.123.3.121` (Tailscale-adres van edge01), **Restrict to domain**: `pixelpeak.test`, niet gebruikt met exit node.
Tailnetgebruikers die `*.pixelpeak.test` opzoeken, krijgen dit adres terug (bediend door de `dnsmasq-ts`-instantie op edge01, interface `tailscale0`).
Naast MagicDNS (`tailadf91f.ts.net`, nameserver `100.100.100.100`), dus twee aparte DNS-regels naast elkaar.

Voor lokale labclients (zonder Tailscale) bestaat geen controle over de labo-DNS-server (10.20.0.1, beheerd door de docent);
die resolven `*.pixelpeak.test` via een eigen `dnsmasq-lab`-instantie op edge01 (labadres 10.20.27.171), te testen met
`dig @10.20.27.171 <naam>.pixelpeak.test` of door de testclient een hosts-bestandregel te geven.

Getest (DNS-01, rechtstreeks op edge01):
| Naam | @10.20.27.171 | @100.123.3.121 |
|---|---|---|
| jellyfin.pixelpeak.test | 10.20.27.171 | 100.123.3.121 |
| map.pixelpeak.test | 10.20.27.171 | 100.123.3.121 |

Nog te doen: dezelfde test vanaf een echte tailnetclient (niet rechtstreeks op edge01), zodra er een tweede testidentiteit/device beschikbaar is.
