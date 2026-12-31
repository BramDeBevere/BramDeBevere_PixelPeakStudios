# Resourcebudget

Aangeboden Proxmox-machine (hard maximum, groepsgrens): 5 vCPU, 15 GB RAM, 75 GB opslag.

## Toegewezen resources per VM

| VM | Rol | vCPU | RAM | Max disk |
|---|---|---:|---:|---:|
| edge01 | filtering, Tailscale, interne DNS, Traefik | 1 | 1536 MB | 10 GB |
| media01 | Tailscale, Jellyfin, Authentik, PostgreSQL, worker, adminapp, uitnodigingspagina | 2 | 5632 MB | 28 GB |
| game01 | Tailscale, Minecraft Java, beperkte wereldkaartservice | 2 | 3584 MB | 12 GB |
| **Totaal** | | **5** | **10752 MB (~10,5 GB)** | **50 GB** |

Marge t.o.v. het groepsmaximum: 0 vCPU, ~4,25 GB RAM, 25 GB disk vrij voor Proxmox-host, overhead, logs en tijdelijke bestanden.

Opslag `local-zfs`: 71,25 GB totaal, 50 GB toegewezen aan VM-disks -> ca. 21 GB vrij, boven de vereiste 15 GB.

Ballooning staat uit op alle drie de VM's (geen geheugenovercommit, geen swap-risico).

Deze verdeling volgt exact de richtwaarden uit de opdracht (sectie 5.1), geen afwijking nodig, dus geen aparte motivatie vereist.

## Gemeten verbruik

Momentopname op 2026-12-31 met de testvideo in Jellyfin en een speler in Minecraft, via `sudo docker stats --no-stream`, `free -h` en `df -h /`.

| VM | Geheugen in gebruik | Schijf in gebruik | Belangrijkste container |
|---|---|---|---|
| media01 | 2,0 van 5,3 GiB | 6,0 van 26 GB (25 %) | jellyfin: 3 % CPU, 188 MiB van 1 GiB |
| game01 | 1,4 van 3,3 GiB | 3,1 van 12 GB (30 %) | minecraft: 157 % CPU, 904 MiB van 2,5 GiB |

Authentik-server gebruikte 742 MiB van 1 GiB (72 %). Minecraft heeft een limiet van 1,5 CPU. De gemeten 157 % ligt daar in deze momentopname iets boven.
