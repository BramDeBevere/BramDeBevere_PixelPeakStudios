# PixelPeak Studios: Enterprise Networking (Ch11)

Een beveiligde labomgeving voor een game- en mediastudio op Proxmox: drie Debian-VM's met Tailscale,
Docker Compose, Traefik, Authentik, Jellyfin en Minecraft. Solo gebouwd door Bram De Bevere.

**Nieuw hier? Lees [UITLEG.md](UITLEG.md).** Daarin staat het hele project uitgelegd.

**Stand (29 december 2026):** 27 van de 28 acceptatietests PASS. SEC-01 staat op FAIL (Proxmox-host
bereikbaar voor gasten). Open werk: [STATUS](docs/project/STATUS.md). Deadline: 3 januari 2027.

## Architectuur

```mermaid
flowchart LR
  client["Client<br/>lab of Tailscale"] -->|"HTTP(S) en DNS"| edge["edge01<br/>Traefik, DNS"]
  edge --> media["media01<br/>Jellyfin, Authentik,<br/>adminapp, join-pagina"]
  edge --> map["game01<br/>wereldkaart"]
  client -->|"TCP 25565"| mc["game01<br/>Minecraft"]
```

Uitgebreid schema: [overview.md](docs/architecture/overview.md).

| VM | Lab-IP | Draait |
|---|---|---|
| `edge01` | 10.20.27.171 | Traefik, interne DNS, statuspagina |
| `media01` | 10.20.27.172 | Jellyfin, Authentik, PostgreSQL, adminapp, uitnodigingspagina |
| `game01` | 10.20.27.173 | Minecraft, wereldkaart |

## De vijf toegangspatronen

| Dienst | Beveiliging | Tests |
|---|---|---|
| Jellyfin | login via Authentik (OIDC) | JEL-01, JEL-02 |
| Minecraft | Tailscale-groep en whitelist | MC-01, MC-02 |
| Adminapp | forward auth, groep en TOTP | IAM-01, IAM-02 |
| Uitnodigingspagina | publiek, backend afgeschermd | WEB-01, WEB-02 |
| Wereldkaart | forward auth en groep | MAP-01, MAP-02, MAP-03 |

## Waar vind ik wat

| Ik zoek | Ga naar |
|---|---|
| testresultaten | [acceptance-tests.md](docs/testing/acceptance-tests.md) |
| hoe het gebouwd is | [procesdossier.md](docs/architecture/procesdossier.md) en [runbook](docs/operations/installation-runbook.md) |
| alle documentatie | [docs/](docs/README.md) |

## Mappen

| Map | Inhoud |
|---|---|
| [`docs/`](docs/README.md) | documentatie |
| [`edge01/`](edge01/README.md) | Traefik, DNS en het CA-certificaat |
| [`media01/`](media01/README.md) | Authentik, Jellyfin, adminapp en uitnodigingspagina |
| [`game01/`](game01/README.md) | Minecraft en wereldkaart |
| [`monitoring/`](monitoring/README.md) | resourcewaarschuwingen en statuspagina (bonus) |
| [`proxmox/`](proxmox/vm-inventory.md) | VM-inventaris en [netwerkplan](proxmox/network-plan.md) |
| [`scripts/`](scripts/README.md) | controles en tests |
| [`opdracht/`](opdracht/README.md) | de opdracht van de docent (ongewijzigd) |

## Belangrijk

- Geheimen staan nooit in Git. Zie `.env.example`.
- Gebruik nooit `docker compose down -v`: dat wist de data.
- Deze repo staat publiek. Wachtwoorden en sleutels horen er nooit in.
