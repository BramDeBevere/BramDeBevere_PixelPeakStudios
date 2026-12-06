# VM-inventaris (Proxmox, node EnterpriseNetworking)

Gemeenschappelijk voor alle drie: Debian 13 "trixie" (kernel 6.12.118+deb13-amd64), BIOS SeaBIOS,
ostype l26, cpu x86-64-v2-AES, 1 socket, scsihw virtio-scsi-single, schijf op local-zfs met iothread=1,
net0 VirtIO op vmbr0 met firewall=1 (Proxmox-standaard), Qemu Agent aan, ballooning uit, numa 0.
ISO: debian-13.7.0-amd64-netinst.iso (SHA-512 door Proxmox geverifieerd).

| VM | VM-ID | Cores | Geheugen | Disk | Lab-IP | Tailscale-IP (tag) |
|---|---:|---:|---:|---:|---|---|
| edge01 | 100 | 1 | 1536 MB | 10 GB | 10.20.27.171/16 | 100.123.3.121 (tag:edge) |
| media01 | 101 | 2 | 5632 MB | 28 GB | 10.20.27.172/16 | 100.95.153.67 (tag:media) |
| game01 | 102 | 2 | 3584 MB (3,50 GiB) | 12 GB | 10.20.27.173/16 | 100.68.78.106 (tag:game) |

Alle waarden bevestigd via de Proxmox-webinterface (Hardware-tab per VM), 4 december 2026.
Beheeradres Proxmox-host: 10.20.27.8/24 op vmbr0 (door docent ingesteld, niet gewijzigd).
Opslag `local-zfs`: 71,25 GB totaal; 50 GB toegewezen aan de drie VM-disks.
