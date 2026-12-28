# Bijdrage- en reflectienota - Bram De Bevere

## Bijdrage

Ik heb dit project solo uitgevoerd (decisions-log #50). Er zijn geen andere teamleden:
alle onderdelen vallen onder mijn verantwoordelijkheid.

- Proxmox-VM's en basisinstallatie
- netwerk, Split DNS en Tailscale
- Traefik en backendisolatie
- Authentik, Jellyfin, adminapp en uitnodigingspagina
- Minecraft en wereldkaart
- tests en documentatie

Ik gebruikte een AI-chatassistent voor stappen, commando's, foutzoeken en documentatie
(zie procesdossier.md, gebruikte bronnen).

## Bestede tijd

Ongeveer 35 uur (eigen schatting). De richtwaarde in de opdracht is 25 tot 30 uur.

## Reflectie voor de verdediging

### Wat goed ging

- Van de 28 acceptatietests staan er 27 op PASS. SEC-01 staat op FAIL.
- Het patroon voor backendisolatie uit stap 014 kon ik hergebruiken voor de poorten 8082, 8083 en 8096.
- Bij uitval van authentik-server weigerden een nieuwe Jellyfin-login, de adminapp en de kaart, en bleef de join-pagina bereikbaar (FAIL-01).

### Wat lastig was

- Backendisolatie: Docker vertaalt de poort voor de DOCKER-USER-keten, en mijn eerste DROP-regel blokkeerde ook de antwoorden.
- De Jellyfin-plugin eiste HTTPS, waardoor ik tijdens de koppeling een eigen CA moest opzetten.
- Controleren of een test echt bewijst wat ik denk. Proxmox leek bereikbaar als Staff terwijl de labtunnel nog aan stond.

### Architectuur uitleggen

- Web: de client zoekt de naam op via Split DNS op edge01 en komt bij Traefik. Traefik stuurt door naar media01 of game01.
- Adminapp en kaart: Traefik vraagt eerst Authentik (forward auth). Jellyfin gebruikt OIDC met Authentik.
- Minecraft loopt niet via Traefik: Tailscale-policy en whitelist. Op het labpad is 25565 bewust ook zonder Tailscale bereikbaar.
- Netwerktoegang is geen login: wie de server bereikt, heeft daarom nog geen rechten in de applicatie.

### Testresultaten interpreteren

- Een weigering zegt pas iets als ik weet welke laag weigert: netwerk, proxy, Authentik of de applicatie.
- Daarom test ik een toegelaten en een geweigerde bron of gebruiker.
- SEC-01 faalt omdat de Proxmox-host voor gasten bereikbaar is. De VM's zelf zijn voor SSH afgeschermd.

### Troubleshooten

Voorbeeld stap 014: de regel matchte niet (DNAT), daarna werkte de verbinding van edge01 niet meer. Met tcpdump en iptables zag ik dat ook de antwoorden gedropt werden. De oplossing was --ctdir ORIGINAL.

### Eigen bijdrage en wat ik in productie zou doen

Ik bouwde het project solo, met een AI-chatassistent als hulp. In productie zou ik eerst back-ups met een geteste restore voorzien (R-05), Authentik redundant maken (R-02) en lopende Jellyfin-sessies intrekken bij offboarding (R-08).
