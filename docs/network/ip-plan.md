# IP-plan

## Netwerkparameters
| Parameter | Waarde |
|---|---|
| Labnetwerk | 10.20.0.0/16 (masker 255.255.0.0) |
| Groepsblok | 10.20.27.170 t.e.m. 10.20.27.179 |
| Default gateway | 10.20.0.1 |
| DNS (lab) | 10.20.0.1, zoekdomein `lan` |
| Bridge | vmbr0 (één VirtIO-NIC per VM, geen extra bridge of VLAN) |

## Adrestoewijzing
| Adres | Host | Rol | Tailscale-IP | Status |
|---|---|---|---|---|
| 10.20.27.8 | Proxmox (beheer) | door docent ingesteld, /24, niet wijzigen | - | bestaand |
| 10.20.27.170 | Proxmox, buitenste VM | gereserveerd, wachten op antwoord docent | - | gereserveerd |
| 10.20.27.171 | edge01 | Traefik, DNS, Tailscale | 100.123.3.121 (tag:edge) | actief |
| 10.20.27.172 | media01 | Jellyfin, Authentik, adminapp, join-pagina | 100.95.153.67 (tag:media) | actief |
| 10.20.27.173 | game01 | Minecraft, wereldkaart | 100.68.78.106 (tag:game) | actief |
| 10.20.27.174 - .179 | - | reserve | - | vrij |

Opmerkingen: `docker0` (172.17.0.1/16) en `tailscale0` (100.x) zijn geen labadressen.
Open punt: moet de buitenste Proxmox-VM ook een adres in het groepsblok krijgen, of volstaat .8? (vraag aan docent, zie STATUS.md)

## Andere IP-adressen in dit project (niet labadressen)
- pc `bramlaptop`: bron-IP zoals gezien door de VM's over SSH: `10.21.2.100` (gerouteerd, ander subnet dan de VM's)
- Docker-bridge op edge01: `docker0` = `172.17.0.1/16` (Docker-standaard)
