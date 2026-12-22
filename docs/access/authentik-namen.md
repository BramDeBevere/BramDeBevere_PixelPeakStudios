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

De vijf testgebruikers zijn van het type Internal User, elk in precies een groep, en hebben nog geen wachtwoord, behalve `pp-test-media` (gezet in 021.3, enkel bij de student, decisions-log #33 en #39).

## Containers, netwerken en volumes op media01

| Naam | Wat het is |
|---|---|
| `authentik-server` | De Authentik-webserver. Publiceert `127.0.0.1:9000` (SSH-tunnel) en sinds stap 023.1 ook `10.20.27.172:9000`, enkel bereikbaar vanaf edge01 (route `auth.pixelpeak.test`). |
| `authentik-worker` | De achtergrondtaken van Authentik, zelfde image als de server. |
| `authentik-db` | De PostgreSQL-database van Authentik, zonder poort op de host. |
| `media01-authentik` | Docker-netwerk met enkel de server en de worker. |
| `media01-db` | Intern Docker-netwerk (internal) met enkel de drie Authentik-containers. |
| `media01-apps` | Docker-netwerk voor de applicatiecontainers: join-page, jellyfin en adminapp. |
| `adminapp` | De adminapp (meegeleverde app.py), poort 8083 enkel op het labadres van media01 en enkel bereikbaar vanaf edge01. Bereikbaar via Traefik met forward auth (stap 024.2). |
| `authentik-db` en `authentik-data` (volumes) | De named volumes in Compose voor de database en de Authentik-data. Nooit `docker compose down -v` gebruiken, dat wist ze. |

## Enrollmentflow (stap 020.3, Flows and Stages)

| Naam | Wat het is |
|---|---|
| `pp-enrollment` | De flow (Designation Enrollment, titel PixelPeak Enrollment, Authentication: No requirement) waarmee een kandidaat met een uitnodiging een account aanmaakt |
| `pp-enrollment-invitation` | Invitation Stage, order 10. Een uitnodiging is verplicht (Continue flow without invitation staat uit) |
| `pp-enrollment-prompt` | Prompt Stage, order 20, met 5 eigen velden. Validation Policies staat bewust leeg (anders crasht de flow, zie decisions-log #35) |
| `pp-enrollment-field-username`, `-name`, `-email`, `-password`, `-password-repeat` | De 5 Prompts (velden) met de veldsleutels username, name, email, password en password_repeat |
| `pp-enrollment-write` | User Write Stage, order 30: maakt de gebruiker aan als Internal User, inactief, in groep `pp-pending-players`. Geen User Login stage erna |

## Uitnodigingen (Directory > Invitations)

`pp-test-enrollment-NN` zijn testuitnodigingen: eenmalig (Single use) en kort geldig. Na gebruik verwijdert Authentik ze zelf. `pp-test-enrollment-expired` was een uitnodiging die bewust verliep, voor de test van een verlopen uitnodiging. De links staan nooit in Git of in de chat.

## Accounts uit de enrollmentflow

| Gebruiker | Wat het is | Groep |
|---|---|---|
| `nietmijnpp01` | Testkandidaat die via een uitnodiging registreerde, inactief, bewaard als bewijs voor IAM-03 en IAM-05 | geen groepen (sinds 021.2) |
| `pp-demo-candidate11` | Eerdere testregistratie, inactief | `pp-pending-players` |
| `AnonymousUser` | Systeemaccount van Authentik zelf, niet van ons | geen |

## Applicatie en provider voor Jellyfin (stap 023.1, Applications)

| Naam | Wat het is |
|---|---|
| `pp-jellyfin` (applicatie) | De Authentik-applicatie voor Jellyfin. Gebonden aan groep `pp-media-users` (policy binding van het type Group, negate uit, order 0, stap 023.2). Zonder binding is een applicatie mogelijk voor elke ingelogde gebruiker zichtbaar |
| `pp-jellyfin` (provider, OAuth2/OpenID) | De OIDC-provider achter die applicatie: Confidential, Client ID `pp-jellyfin`, redirect-URI strikt `http://jellyfin.pixelpeak.test/sso/OID/redirect/authentik`. Het client secret staat enkel in Authentik en in de Jellyfin-plugin |
| `authentik` (providernaam in de Jellyfin-plugin) | De naam waarmee de plugin deze provider kent, het laatste stuk van de redirect-URI. Geen groep of gebruiker in Authentik |

## Adminapp en TOTP (stap 024.2 en 024.3, Applications en Flows and Stages)

| Naam | Wat het is |
|---|---|
| `pp-admin` (applicatie) | De Authentik-applicatie voor de adminapp, gebonden aan groep `pp-it-admins` |
| `pp-admin` (provider, Proxy) | Forward auth (single application), External host `http://admin.pixelpeak.test`, Authorization Flow `pp-admin-authorization` |
| `authentik Embedded Outpost` | De ingebouwde outpost die `pp-admin` bedient (geen aparte container) |
| `pp-admin-authorization` | De Authorization Flow van de provider `pp-admin` (titel PixelPeak Admin Authorization), bevat enkel `pp-admin-mfa` |
| `pp-admin-mfa` | Authenticator Validation Stage, order 10: enkel TOTP, Last validation threshold seconds=0, Not configured action Deny (⚠ wie hem wanneer aanmaakte is niet onderzocht) |
| `TOTP Authenticator` | Het TOTP-apparaat van `pp-test-itadmin` (type TOTP Device), ingeschreven op 2026-12-20; de seed staat enkel bij de student |
## Wereldkaart (stap 025.1, Applications)

| Naam | Wat het is |
|---|---|
| `pp-map` (applicatie) | De Authentik-applicatie voor de wereldkaart, gebonden aan groep `pp-map-viewers` |
| `pp-map` (provider, Proxy) | Forward auth (single application), External host `http://map.pixelpeak.test`, bediend door de embedded outpost |
