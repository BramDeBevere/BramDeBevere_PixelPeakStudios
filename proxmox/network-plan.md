# Netwerkplan Proxmox

- Node EnterpriseNetworking, beheeradres 10.20.27.8/24 op vmbr0 (door de docent ingesteld, niet gewijzigd).
- De drie VM's hebben elk een VirtIO-netwerkkaart op vmbr0, zonder extra bridge of VLAN.
- Labnetwerk 10.20.0.0/16, gateway en DNS 10.20.0.1.
- VM-adressen: edge01 10.20.27.171, media01 10.20.27.172, game01 10.20.27.173.
- Segmentatie gebeurt op de VM's (firewallregels en Docker-netwerken) en met de Tailscale-policy.
- Bekende beperking: de Proxmox-host (8006 en 22) is voor een gast op het labpad bereikbaar (SEC-01, issue T-01).

Details: ../docs/network/ip-plan.md, ../docs/network/zones-access-matrix.md en vm-inventory.md.