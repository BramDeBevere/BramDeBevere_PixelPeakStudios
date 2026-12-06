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
