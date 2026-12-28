# Procesdossier PixelPeak Studios

Solo gebouwd door Bram De Bevere. Dit dossier volgt eis 9.1. Het architectuurschema staat in `overview.md`, de details in `../operations/installation-runbook.md` ("runbook"). Met `#n` wordt een rij uit `decisions/decisions-log.md` bedoeld, met test-ID's de matrix in `../testing/acceptance-tests.md`.

## 1. Chronologische bouwvolgorde per laag

De eerste commit is van 2026-12-04. VM-werk van voor die commit is achteraf gedocumenteerd, de commits tonen daar dus niet het bouwmoment.

### 1.1 VM's en basis (stappen 002-005, t.e.m. 4 december)

Drie Debian 13-VM's (edge01, media01, game01) binnen het resourcebudget, met vaste adressen, SSH met sleutels en Docker uit de officiële apt-repository.

- Keuzes: #1-#9.
- Commits: `12b918d`, `ac2fd05`, `d6f9c05`, `0cfc64f`.
- Klaar toen: de toegewezen resources binnen het budget bleven en SSH zonder sleutel geweigerd werd. Tests: PVE-01, MGT-01.

### 1.2 Netwerk en VPN (stappen 006-011, 4-6 december)

Eerst een apart tailnet met tags en een policy, daarna de zonematrix en Split DNS met twee dnsmasq-instanties.

- Keuzes: #10-#13, #16.
- Commits: `9363a89`, `e44153f`, `3ddfee7`.
- Klaar toen: de ingebouwde policytests slaagden en een echte tailnetclient de namen kon opzoeken. Tests: DNS-01, VPN-01 t.e.m. VPN-04 (deels pas later uitgevoerd).

### 1.3 Reverse proxy en publieke pagina (stappen 012-014, 4-7 december)

Traefik op edge01 met de file-provider, de uitnodigingspagina op media01 als eerste route, daarna de afscherming van de backendpoort.

- Keuzes: #17-#20.
- Commits: `b53b98c`, `1f6310a`, `0f5fb7b`, `4287409`.
- Klaar toen: de pagina via Traefik 200 gaf en rechtstreeks enkel vanaf edge01 bereikbaar was, ook na een herstart. Tests: WEB-01, WEB-02.

### 1.4 Minecraft en wereldkaart (stappen 015-018, 7-8 december)

Minecraft met whitelist en zonder RCON, daarna een statische wereldkaart met een eigen script en dezelfde backendafscherming.

- Keuzes: #21-#29.
- Commits: `01fc6f5`, `11439ba`, `69ff96b`, `933bd61`, `003d49c`.
- Klaar toen: de speler kon joinen, de poorten verklaard waren en poort 8082 enkel voor edge01 openstond. Tests: MC-01, VPN-02, VPN-03.

### 1.5 Identity (stappen 019-021, 8-10 december)

Authentik met PostgreSQL in aparte Docker-netwerken, daarna groepen, testidentiteiten, enrollment, audit, offboarding en sessies.

- Keuzes: #30-#39.
- Commits: `7db7346`, `a4f1ba1`, `b80869c`, `cfe1a25`, `9c7d891`, `1032db8`, `a0f5317`, `4bb8715`, `6f53d53`, `ca8fb1e`.
- Klaar toen: de containers healthy waren, een uitnodiging een inactief account zonder rechten gaf en ongeldige uitnodigingen geweigerd werden. Tests: IAM-03, IAM-04, IAM-05, IAM-06.

### 1.6 Applicaties achter identity (stappen 022-025, 10-22 december)

Jellyfin eerst zonder login-koppeling, dan de adminapp-container, dan Jellyfin via OIDC, daarna forward auth met TOTP op de adminapp en forward auth op de kaart.

- Keuzes: #40-#48.
- Commits: `eac3ed3`, `d33ccde`, `e4eb1de`, `dc2cb48`, `9b26403`, `0d8bf96`, `1f018e9`, `121fd38`, `f196404`, `16b3b55`, `9db5158`, `f2707be`, `691bd11`, `3c33883`, `754d802`, `dfb0a2f`, `4cdb5dd`.
- Klaar toen: per dienst een toegelaten en een geweigerde gebruiker getest waren en de backend niet te omzeilen was. Tests: JEL-01, JEL-02, IAM-01, IAM-02, MAP-01 t.e.m. MAP-03, PRX-02.

### 1.7 Tests en afronding (stappen 026-030, 22-27 december)

Uitvaltest, testmatrix, incidentrapport, risicoregister en architectuurschema.

- Keuzes: #49-#51.
- Commits: `db6677a`, `965631f`, `d0fa7ae`, `fd00f06`, `d8bff58`, `2b07ee2`, `5ca0b30`, `96bbce4`, `c5f5ee7`, `de43689`.
- Resultaat: 27 tests PASS en 1 FAIL. SEC-01 faalt omdat de Proxmox-host voor gasten bereikbaar is (#51, issue T-01). Test: FAIL-01 voor de uitval van Authentik.
