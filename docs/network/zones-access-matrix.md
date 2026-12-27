# Zones en toegangsregelmatrix

## Zones (eis 6.3)

| Zone | Inhoud in deze opdracht |
|---|---|
| Staff | gewone tailnetgebruiker (Google-identiteit), geauthenticeerd via Authentik als pp-media-users |
| IT | IT-beheerdersidentiteit, Authentik-groep pp-it-admins, SSH-sleutelbeheer |
| Media services | media01: Jellyfin, Authentik, PostgreSQL, worker, adminapp, uitnodigingspagina |
| Game | game01: Minecraft, wereldkaartbackend |
| Management | SSH (poort 22) op de drie VM's, Proxmox-webinterface |
| Guest | elke labclient zonder Tailscale en zonder Authentik-login, behalve de beheerpc (decisions-log #50) |
| DMZ/edge | edge01: Traefik, interne DNS, Tailscale-ingress |

Guest is vastgelegd in decisions-log #50.

## Toegangsregelmatrix (minstens 12 stromen, eis 6.3)

| Bron | Doel | Protocol/poort | Actie | Reden | Enforcement point | Test-ID |
|---|---|---|---|---|---|---|
| Guest-testclient | join.pixelpeak.test (edge01) | tcp/80 | allow | publieke uitnodigingspagina zonder login | Traefik (edge01) | WEB-01 |
| Guest-testclient | interne zones / management | elk | deny | Guest bereikt geen interne of managementzone | VM's: INPUT-regel op tcp/22 en DOCKER-USER op de backends; Proxmox-host (8006, 22) niet afgeschermd | SEC-01 (FAIL, T-01) |
| gewone tailnetgebruiker (Staff) | edge01 (tag:edge) | tcp/80,443,53 + udp/53 | allow | DNS en Traefik bereikbaar; Authentik beslist daarna over apps | Tailscale-grants | VPN-01, DNS-01 |
| Staff / playtester | managementinterfaces (ssh 22, Proxmox 8006) | tcp/22, tcp/8006 | deny | Staff/playtester mag geen beheerinterface bereiken | sshd (pubkey-only, geen account), geen Tailscale-grant naar die poorten, Proxmox is via het labpad wel bereikbaar (login vereist) | SEC-02 |
| IT-beheerder | edge01 / media01 / game01 | tcp/22 | allow | beheer via SSH met sleutel | sshd (sleutel, eigen account); op het labpad enkel vanaf 10.21.2.100 | MGT-01 |
| Traefik (edge01) | media01 backendpoorten (Jellyfin, adminapp, join-page) op labadres | tcp (per dienst) | allow, alleen vanaf edge01 | Traefik moet backends bereiken, niemand anders | host-firewall/publish alleen labadres + bron-restrictie | PRX-01, WEB-02 |
| eindgebruiker (rechtstreeks) | media01:8096 (Jellyfin) | tcp/8096 | deny | Jellyfin niet rechtstreeks bereikbaar | host-firewall (geen publish op 0.0.0.0, enkel labadres + bronfilter) | PRX-02 |
| Traefik (edge01) | game01 kaartbackend op labadres | tcp (kaartpoort) | allow, alleen vanaf edge01 | kaartbackend bereikbaar via proxy, niet rechtstreeks | host-firewall, bron-restrictie | MAP-03 |
| eindgebruiker (rechtstreeks) | game01 kaartbackend | tcp (kaartpoort) | deny | kaartbackend niet rechtstreeks bereikbaar voor eindgebruikers | host-firewall | MAP-03 |
| Minecraft-groep (Tailscale) | game01 (tag:game) | tcp/25565 | allow | enige functionele Tailscale-gebruikersautorisatie | Tailscale-grants | VPN-02 |
| gewone tailnetgebruiker (geen Minecraft-groep) | game01 (tag:game) | tcp/25565 | deny | media-only gebruiker bereikt Minecraft niet | Tailscale-grants (deny by omission) | VPN-03 |
| elke bron | game01 RCON | tcp/25575 | deny | RCON uit, poort dicht | container-config (RCON disabled), geen publish | MC-02 |
| Authentik-componenten (media01) | PostgreSQL (media01) | tcp/5432 | allow, alleen vanaf Authentik-netwerk | enige component die de database nodig heeft | Docker-netwerksegmentatie (apart DB-netwerk) | n.v.t. (intern, zie PRX-03) |
| overige containers/host | PostgreSQL (media01) | tcp/5432 | deny | database niet breed bereikbaar, geen hostpoort | Docker-netwerkisolatie, geen host-publish | PRX-03 |
| externe bron | Traefik-dashboard (edge01) | tcp/8080 (dashboard) | deny (of alleen geauthenticeerd) | dashboard niet onbeveiligd bereikbaar | Traefik-config (auth/niet gepubliceerd) | PRX-03 |
| aangemelde gebruiker in pp-map-viewers | map.pixelpeak.test | tcp/80 | allow | groepsgebonden toegang wereldkaart | Traefik forwardAuth (edge01), embedded outpost op media01 | MAP-01 |
| aangemelde gebruiker zonder pp-map-viewers | map.pixelpeak.test | tcp/80 | deny | alleen bedoelde groep krijgt kaarttoegang | Authentik forward auth | MAP-02 |
| pp-it-admins + TOTP | admin.pixelpeak.test | tcp/80 | allow | adminapp alleen voor IT met step-up MFA | Authentik forward auth + TOTP | IAM-01 |
| alle anderen | admin.pixelpeak.test | tcp/80 | deny | adminapp niet breed toegankelijk | Authentik forward auth | IAM-01, IAM-02 |
| al het overige, niet expliciet toegestane verkeer | alle zones | elk | deny | deny by omission | Tailscale-grants (geen match) + host-firewalls (geen regel = block) | n.v.t. |

19 stromen, ruim boven het vereiste minimum van 12. De rijen met "n.v.t." bij test-ID worden gekoppeld zodra de testmatrix (`docs/testing/acceptance-tests.md`) volledig is opgesteld (stap 027 in STAPPENPLAN.md).

Status van de technische afdwinging per rij: zie STATUS.md. De backendisolatie van media01:8081 (WEB-02) werkt sinds 2026-12-06 (zie decisions-log #20). De backendisolatie van game01:8082 (kaartbackend, netwerkdeel van MAP-03) werkt sinds 2026-12-08 (zie decisions-log #29 en `docs/operations/installation-runbook.md` sectie 15); de header-spoofingtest van MAP-03 is gedaan in stap 025.3. De Minecraft-rijen (VPN-02, VPN-03 en het RCON-deel van MC-02) zijn getest op 2026-12-07; zie `docs/operations/installation-runbook.md` sectie 13 en `docs/access/tailscale-policy.md`.

⚠ Verduidelijking SEC-01/poort 25565 (toegevoegd 2026-12-07, zie decisions-log #26): de rij "Guest-testclient
-> interne zones/management: deny" (SEC-01) blijft het uitgangspunt. Poort 25565 op game01 is echter bewust
ook op het labadres bereikbaar zonder Tailscale (decisions-log #22), omdat het Minecraft-protocol niet via
Traefik/HTTP geproxyd wordt en zowel het labpad als het Tailscale-pad moesten werken. Dit is dus een bewust
aanvaarde, beperkte uitzondering - enkel dat ene protocol/die ene poort, geen andere game01-dienst en geen
managementtoegang (22 blijft sleutel-only, 25575/RCON is dicht, bevestigd in stap 016) - geen fout in de
SEC-01-test. Te herevalueren in het risicoregister (stap 029).
