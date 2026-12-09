# Authentik: uitleg van alle namen

Korte uitleg voor een nieuwe lezer (mens of AI): wat betekent elke naam die in Authentik staat? De Authentik-interface staat in het Engels. Details en bewijs: `docs/operations/installation-runbook.md` sectie 16 tot en met 18 en de decisions-log (#30 tot en met #33). Komt er een nieuwe naam bij (groep, gebruiker, flow, stage, policy, applicatie, provider, outpost), voeg hem hier dan meteen toe.

## Afspraken over namen

| Deel | Betekenis |
|---|---|
| `pp` | PixelPeak, de studio uit de opdracht (PixelPeak Studios). Groepen en gebruikers die wij zelf maken beginnen met `pp-`, zodat ze te onderscheiden zijn van de standaardnamen van Authentik die met `authentik` beginnen. |
| `pp-test-` | Testidentiteit: een nepaccount om een recht afzonderlijk te kunnen aantonen. Geen echte persoon. |
| kleine letters met koppeltekens | Afspraak voor onze eigen namen, zonder spaties of hoofdletters. |

## Groepen (Directory > Groups)

Een groep bepaalt wat iemand mag. Aangemaakt in stap 020.1, alle zonder supergebruiker-rechten. De groepen komen uit eis 6.6 van de opdracht. Voorlopig regelen de groepen nog niets, want de forward auth en de Jellyfin-koppeling komen pas in de stappen 023 tot en met 025.

| Groep | Wat de naam betekent | Bedoeld voor | Geeft zelf nooit |
|---|---|---|---|
| `pp-pending-players` | pending = in afwachting, players = kandidaat-spelers | Nieuw ingeschreven kandidaten die nog niet zijn goedgekeurd | Toegang tot Jellyfin, de wereldkaart, Minecraft of beheer |
| `pp-playtesters` | goedgekeurde Minecraft-playtesters | Spelers die mogen meespelen | Kaart- of Jellyfin-toegang, en geen Minecraft-netwerktoegang (dat is de aparte Tailscale-groep `group:minecraft-players` plus de Minecraft-whitelist) |
| `pp-map-viewers` | mensen die de kaart mogen bekijken | De wereldkaart op `map.pixelpeak.test` (stap 025) | Jellyfin, Minecraft of beheer |
| `pp-media-users` | Jellyfin-gebruikers | Jellyfin (stap 023) | Kaart, Minecraft of beheer |
| `pp-it-admins` | IT-beheerders | De adminapp op `admin.pixelpeak.test` met TOTP (stap 024) | Beheerrechten in Authentik zelf (is_superuser staat uit) |

## Standaardgroepen van Authentik

Deze bestonden al bij de installatie, wij hebben ze niet gemaakt.

| Groep | Betekenis |
|---|---|
| `authentik Admins` | De beheerdersgroep met supergebruiker-rechten (is_superuser = t). Bevat `akadmin`. Dit is de enige groep met die vlag. |
| `authentik Agent-Users` | Standaardgroep van Authentik, door ons niet gebruikt. Precieze betekenis ⚠ onzeker, nog niet onderzocht. |
| `authentik Read-only` | Standaardgroep van Authentik, door ons niet gebruikt. Precieze betekenis ⚠ onzeker, nog niet onderzocht. |

## Gebruikers (Directory > Users)

| Gebruiker | Wat het is | Groep |
|---|---|---|
| `akadmin` | De eerste beheerder, aangemaakt bij de setup (stap 019.3). Het wachtwoord heeft alleen de student. | `authentik Admins` |
| `pp-test-pending` | Testidentiteit voor een nieuw account dat nog niets mag (IAM-05) | `pp-pending-players` |
| `pp-test-playtester` | Testidentiteit die enkel playtester is, om te bewijzen dat die groep op zichzelf niets geeft (stap 020.5) | `pp-playtesters` |
| `pp-test-media` | Testidentiteit voor Jellyfin-toegang (JEL-01) | `pp-media-users` |
| `pp-test-map` | Testidentiteit voor kaarttoegang (MAP-01) | `pp-map-viewers` |
| `pp-test-itadmin` | Testidentiteit voor de adminapp (IAM-01), geen beheerder van Authentik zelf | `pp-it-admins` |

De vijf testgebruikers zijn van het type Internal User, elk in precies een groep, en hebben nog geen wachtwoord (decisions-log #33).

## Containers, netwerken en volumes op media01

| Naam | Wat het is |
|---|---|
| `authentik-server` | De Authentik-webserver. Publiceert tijdelijk enkel `127.0.0.1:9000`, bereikbaar via een SSH-tunnel. |
| `authentik-worker` | De achtergrondtaken van Authentik, zelfde image als de server. |
| `authentik-db` | De PostgreSQL-database van Authentik, zonder poort op de host. |
| `media01-authentik` | Docker-netwerk met enkel de server en de worker. |
| `media01-db` | Intern Docker-netwerk (internal) met enkel de drie Authentik-containers. |
| `media01-apps` | Docker-netwerk voor de applicatiecontainers, nu enkel de join-page. |
| `authentik-db` en `authentik-data` (volumes) | De named volumes in Compose voor de database en de Authentik-data. Nooit `docker compose down -v` gebruiken, dat wist ze. |

## Nog te maken

De namen van de enrollmentflow en de uitnodigingen (stap 020.3) en van de applicaties, providers en outpost (stappen 023 tot en met 025) komen hier bij zodra ze bestaan.
