# PixelPeak Studios: Enterprise Networking (Ch11)

Een beveiligde labomgeving voor een game- en mediastudio op Proxmox: drie Debian-VM's met Tailscale, Docker Compose, Traefik, Authentik, Jellyfin en Minecraft.

**Nieuw hier? Lees [UITLEG.md](UITLEG.md).** Daarin staat het hele project uitgelegd.

## In één oogopslag

| VM | Lab-IP | Draait |
|---|---|---|
| `edge01` | 10.20.27.171 | Traefik, interne DNS, statuspagina |
| `media01` | 10.20.27.172 | Jellyfin, Authentik, PostgreSQL, adminapp, uitnodigingspagina |
| `game01` | 10.20.27.173 | Minecraft, wereldkaart |

**Stand (29 december 2026):** 27 van de 28 acceptatietests PASS. SEC-01 staat op FAIL (Proxmox-host bereikbaar voor gasten). Deadline: 3 januari 2027.

## Mappen

| Map | Inhoud |
|---|---|
| [`docs/`](docs/README.md) | Alle documentatie, met een eigen inhoudsopgave |
| [`edge01/`](edge01/README.md) | Traefik, DNS en het CA-certificaat |
| [`media01/`](media01/README.md) | Authentik, Jellyfin, adminapp en uitnodigingspagina |
| [`game01/`](game01/README.md) | Minecraft en wereldkaart |
| [`monitoring/`](monitoring/README.md) | Resourcewaarschuwingen en statuspagina (bonus) |
| [`proxmox/`](proxmox/vm-inventory.md) | VM-inventaris en netwerkplan |
| [`scripts/`](scripts/README.md) | Controles en tests |
| [`opdracht/`](opdracht/README.md) | De opdracht van de docent (ongewijzigd) |

## Belangrijk

- Geheimen staan nooit in Git. Zie `.env.example`.
- Gebruik nooit `docker compose down -v`: dat wist de data.
- Deze repo blijft privé.
