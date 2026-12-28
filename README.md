# PixelPeak Studios - Ch11 Enterprise Networking

Integratieopdracht Enterprise Networking: een enterprise-labomgeving voor een game- en mediastudio,
gebouwd op Proxmox (drie Debian-VM's: `edge01`, `media01`, `game01`) met Tailscale, Docker/Compose,
Traefik, Jellyfin, Minecraft en centrale identiteit via Authentik.

Dit project wordt solo uitgevoerd. Volgens de student liet de docent de keuze vrij (decisions-log #50).

## Structuur

- `opdracht/` - de opdracht van de docent (opdrachttekst en meegeleverde bestanden, ongewijzigd), bron voor alle eisen
- `docs/architecture/` - architectuuroverzicht, resourcebudget, beslissingsnotities
- `docs/network/` - IP-plan, zones en toegangsregelmatrix
- `docs/access/` - Tailscale-policy, reverse proxy, identity-accessmatrix, enrollment-lifecycle
- `docs/operations/` - installatie-runbook, incidentrapport
- `docs/testing/` - acceptatietests, risicoregister
- `proxmox/` - VM-inventaris en netwerkplan
- `edge01/`, `media01/`, `game01/` - Compose-bestanden en configuratie per VM
- `scripts/` - hulpscripts

## Status

Het project is gebouwd en getest. De eindcheck (stap 033) loopt, SEC-01 staat nog op FAIL. Zie `STATUS.md` (repo-root) voor de actuele stand en `STAPPENPLAN.md` voor het volledige
stappenplan. Een nieuwe chat/AI start altijd bij `START.md`.
