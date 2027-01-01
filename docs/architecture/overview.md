# Architectuuroverzicht PixelPeak Studios

## Schema

De nummers 3.1 tot 3.5 zijn de vijf toegangspatronen uit de opdracht.

```mermaid
flowchart TB
  TS["Externe client via Tailscale<br/>Split DNS pixelpeak.test"]
  LAB["Lokale labclient<br/>10.20.0.0/16"]

  subgraph PVE["Proxmox 10.20.27.8, bridge vmbr0, groepsblok 10.20.27.170-179"]
    subgraph EDGE["edge01 - 10.20.27.171 / 100.123.3.121 (tag:edge)"]
      DNS["dnsmasq-lab en dnsmasq-ts<br/>53 tcp/udp"]
      TR["Traefik<br/>web :80, websecure :443 (enkel auth)"]
      ST["statuspagina nginx<br/>status.pixelpeak.test"]
    end
    subgraph MEDIA["media01 - 10.20.27.172 / 100.95.153.67 (tag:media)"]
      subgraph APPS["Docker-netwerk media01-apps"]
        JOIN["join-page :8081"]
        JF["Jellyfin :8096"]
        ADM["adminapp :8083"]
      end
      subgraph AKNET["Docker-netwerk media01-authentik"]
        AK["Authentik server :9000<br/>met embedded outpost"]
        WK["Authentik worker"]
      end
      subgraph DBNET["Docker-netwerk media01-db (internal)"]
        PG["PostgreSQL 5432<br/>niet gepubliceerd"]
      end
    end
    subgraph GAME["game01 - 10.20.27.173 / 100.68.78.106 (tag:game)"]
      MAP["wereldkaart nginx :8082"]
      MC["Minecraft :25565<br/>whitelist, RCON uit"]
    end
  end

  TS -->|"DNS en HTTP(S), elke tailnetgebruiker"| EDGE
  LAB -->|"DNS en HTTP(S)"| EDGE
  TR -->|"3.1 jellyfin.pixelpeak.test"| JF
  TR -->|"3.3 admin.pixelpeak.test, forward auth + pp-it-admins + TOTP"| ADM
  TR -->|"3.4 join.pixelpeak.test, geen login"| JOIN
  TR -->|"3.5 map.pixelpeak.test, forward auth + pp-map-viewers"| MAP
  TR -->|"auth.pixelpeak.test en forwardAuth-controle"| AK
  TR -->|"status.pixelpeak.test, enkel beheerpc"| ST
  JF -.->|"3.1 OIDC via https://auth.pixelpeak.test"| TR
  AK --> PG
  WK --> PG
  TS -->|"3.2 TCP 25565, enkel group:minecraft-players"| MC
  LAB -->|"3.2 TCP 25565 rechtstreeks"| MC
```

Backendpoorten 8081, 8083, 8096 en 9000 (media01) en 8082 (game01) aanvaarden enkel verkeer van edge01 (DOCKER-USER). Authentik luistert op media01 ook op 127.0.0.1:9000.

## Toelichting

### Basis

- Drie Debian-VM's op een Proxmox-host: edge01 is de toegang voor webverkeer, media01 draait media en identiteit, game01 draait Minecraft en de wereldkaart.
- Namen: tailnetclients krijgen via Split DNS het Tailscale-adres van edge01. Labclients gebruiken dnsmasq-lab (10.20.27.171) of een hosts-regel. game.pixelpeak.test wijst in beide gevallen naar game01.
- Tailscale bepaalt wie kan verbinden, Traefik waar een verzoek heen gaat, Authentik en de applicatie wie iets mag.

### 3.1 Jellyfin

1. De client opent http://jellyfin.pixelpeak.test en komt op Traefik (edge01).
2. Traefik stuurt door naar media01:8096.
3. Bij een SSO-login gaat de browser naar Authentik op https://auth.pixelpeak.test (OIDC authorization code flow).
4. Jellyfin haalt de tokens op bij Authentik, ook via edge01.
5. Alleen pp-media-users wordt toegelaten.

### 3.2 Minecraft

Geen Traefik en geen Authentik. Een labclient verbindt rechtstreeks met 10.20.27.173:25565. Een externe speler verbindt met 100.68.78.106:25565 en moet in group:minecraft-players zitten. In beide gevallen controleert de whitelist de speler.

### 3.3 Adminapp

1. De client opent http://admin.pixelpeak.test en komt op Traefik.
2. Traefik vraagt de outpost van Authentik (media01:9000) of het verzoek mag (forward auth).
3. Zonder sessie volgt een login. Alleen pp-it-admins met TOTP komt door.
4. Pas dan stuurt Traefik door naar media01:8083, met de identity-headers van Authentik.

### 3.4 Uitnodigingspagina

Traefik stuurt http://join.pixelpeak.test zonder login door naar de statische pagina op media01:8081. Als publieke buitenzijde geldt elke labclient in 10.20.0.0/16 zonder Tailscale- of Authentik-login. Registreren gebeurt apart in Authentik en kan alleen met een persoonlijke uitnodiging.

### 3.5 Wereldkaart

Zelfde keten als de adminapp (zonder TOTP): forward auth, alleen pp-map-viewers, daarna door naar game01:8082.

### Uitval en beperkingen

- Valt Authentik uit, dan slagen nieuwe logins niet en geven adminapp en wereldkaart een fout. De uitnodigingspagina blijft bereikbaar.
- Een lopende Jellyfin-sessie blijft werken na deactivatie in Authentik en ook als Authentik uitvalt. Trek bij offboarding dus ook de Jellyfin-aanmelding in.
- Alleen auth.pixelpeak.test heeft TLS (eigen CA). De andere webroutes gebruiken HTTP.
- Er is een break-glassaccount voor Jellyfin (docs/access/break-glass.md).

Testresultaten: docs/testing/acceptance-tests.md. Restrisico's: docs/testing/risk-register.md.
