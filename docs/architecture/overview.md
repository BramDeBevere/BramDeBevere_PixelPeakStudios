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
  JF -.->|"3.1 OIDC via https://auth.pixelpeak.test"| TR
  AK --> PG
  WK --> PG
  TS -->|"3.2 TCP 25565, enkel group:minecraft-players"| MC
  LAB -->|"3.2 TCP 25565 rechtstreeks"| MC
```

Backendpoorten 8081, 8083, 8096 en 9000 (media01) en 8082 (game01) aanvaarden enkel verkeer van edge01 (DOCKER-USER). Authentik luistert op media01 ook op 127.0.0.1:9000.
