# PixelPeak Studios: Enterprise Networking (Ch11)

Dit is mijn labomgeving voor een kleine game- en mediastudio. Ze draait op Proxmox met drie Debian VM's en gebruikt Tailscale, Docker Compose, Traefik, Authentik, Jellyfin en Minecraft. Ik heb dit project alleen gemaakt.

Begin bij [UITLEG.md](UITLEG.md). Daar leg ik het hele project uit.

27 van de 28 testen slagen. SEC-01 faalt omdat een gast de Proxmox host nog kan bereiken.

## Schema

```mermaid
flowchart LR
  client["Client in het lab of via Tailscale"]
  subgraph E["edge01"]
    traefik["Traefik"]
    dns["DNS"]
    status["Statuspagina"]
  end
  subgraph M["media01"]
    join["Uitnodigingspagina"]
    jf["Jellyfin"]
    admin["Adminapp"]
    ak["Authentik"]
  end
  subgraph G["game01"]
    map["Wereldkaart"]
    mc["Minecraft"]
  end
  client -->|"DNS"| dns
  client -->|"HTTP en HTTPS"| traefik
  traefik --> status
  traefik --> join
  traefik --> jf
  traefik --> admin
  traefik --> ak
  traefik --> map
  client -->|"TCP 25565"| mc
```

Het uitgebreide schema staat in [overview.md](docs/architecture/overview.md).

| VM | Lab IP | Wat draait er |
|---|---|---|
| `edge01` | 10.20.27.171 | Traefik, DNS en statuspagina |
| `media01` | 10.20.27.172 | Jellyfin, Authentik, PostgreSQL, adminapp en uitnodigingspagina |
| `game01` | 10.20.27.173 | Minecraft en wereldkaart |

## Toegang per dienst

| Dienst | Beveiliging | Testen |
|---|---|---|
| Jellyfin | login via Authentik (OIDC) | JEL-01, JEL-02 |
| Minecraft | Tailscale groep en whitelist | MC-01, MC-02 |
| Adminapp | forward auth, groep en TOTP | IAM-01, IAM-02 |
| Uitnodigingspagina | publiek, backend afgeschermd | WEB-01, WEB-02 |
| Wereldkaart | forward auth en groep | MAP-01, MAP-02, MAP-03 |

## Waar vind je wat

| Je zoekt | Ga naar |
|---|---|
| testresultaten | [acceptance-tests.md](docs/testing/acceptance-tests.md) |
| hoe het gebouwd is | [procesdossier.md](docs/architecture/procesdossier.md) en [runbook](docs/operations/installation-runbook.md) |
| alle documentatie | [docs/](docs/README.md) |

## Mappen

| Map | Inhoud |
|---|---|
| [`docs/`](docs/README.md) | documentatie |
| [`edge01/`](edge01/README.md) | Traefik, DNS en CA certificaat |
| [`media01/`](media01/README.md) | Authentik, Jellyfin, adminapp en uitnodigingspagina |
| [`game01/`](game01/README.md) | Minecraft en wereldkaart |
| [`monitoring/`](monitoring/README.md) | waarschuwingen en statuspagina (bonus) |
| [`proxmox/`](proxmox/vm-inventory.md) | VM overzicht en [netwerkplan](proxmox/network-plan.md) |
| [`scripts/`](scripts/README.md) | controles en testen |
| [`opdracht/`](opdracht/README.md) | de opdracht van de docent |

## Belangrijk

- Geheimen staan niet in Git. Kijk in `.env.example` welke waarden nodig zijn.
- Gebruik nooit `docker compose down -v` want dat wist de data.
