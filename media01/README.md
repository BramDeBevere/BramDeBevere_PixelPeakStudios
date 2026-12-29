# media01 (10.20.27.172)

Media en identiteit. Op de VM staat alles in `~/media01`.

| Onderdeel | Wat | Poort |
|---|---|---|
| `compose.yml` | Alle containers van media01 | |
| `join-page/` | Openbare uitnodigingspagina | 8081 |
| `adminapp/` | Adminapp (meegeleverde `app.py`) | 8083 |
| Jellyfin | Mediaserver | 8096 |
| `authentik/` | Uitleg over Authentik | 9000 |

Alleen op de VM, niet in Git: `.env`, `jellyfin/media/` en `jellyfin/pp-ca-bundle.crt`.

De poorten zijn alleen vanaf edge01 bereikbaar ([runbook](../docs/operations/installation-runbook.md), sectie 12).
