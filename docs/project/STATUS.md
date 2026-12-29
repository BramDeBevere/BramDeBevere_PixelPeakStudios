# STATUS

Laatst bijgewerkt: 2026-12-29. Deadline: 3 januari 2027.

Dit bestand toont enkel de actuele stand. De volledige logboekgeschiedenis, met de genummerde open problemen
waar andere documenten naar verwijzen, staat in [STATUS-historiek.md](STATUS-historiek.md).

## Stand

| Onderdeel | Stand |
|---|---|
| Acceptatietests | 27 PASS, 1 FAIL (SEC-01), zie [acceptance-tests.md](../testing/acceptance-tests.md) |
| Stappenplan | alles afgevinkt behalve 033 (eindcheck), zie [STAPPENPLAN.md](STAPPENPLAN.md) |
| Bonus (stap 034) | CI-checks, policytests, resourcewaarschuwingen en statuspagina afgerond |
| Containers | op 2026-12-28 stonden alle 10 containers op Up |

## Wat werkt en getest is

| Dienst | Toegang | Bewijs |
|---|---|---|
| Uitnodigingspagina | publiek in het lab, via Traefik | WEB-01, WEB-02 |
| Jellyfin | OIDC via Authentik, enkel `pp-media-users` | JEL-01, JEL-02, PRX-02 |
| Adminapp | forward auth, `pp-it-admins` en TOTP | IAM-01, IAM-02 |
| Wereldkaart | forward auth, `pp-map-viewers` | MAP-01, MAP-02, MAP-03 |
| Minecraft | lab rechtstreeks, extern via Tailscale-groep, whitelist | MC-01, MC-02, VPN-02, VPN-03 |
| Enrollment en lifecycle | persoonlijke uitnodiging, pending, goedkeuring | IAM-03 t.e.m. IAM-06 |
| Uitval van Authentik | beschermde diensten sluiten | FAIL-01 |

## Exacte volgende actie

033.1: de eindchecklist uit de opdracht (sectie 15) aflopen. GEBLOKKEERD op het antwoord van de docent over een
firewall op de Proxmox-host (SEC-01).

## Open werk

| Wat | Eis | Toelichting |
|---|---|---|
| SEC-01 | 6.3 | Proxmox-host (8006, 22) is voor een gast bereikbaar (issue T-01) |
| Analyse direct, peer relay of DERP, en zichtbaarheidstabel | 6.4 | nog niet gemeten en niet beschreven |
| CPU-limiet voor Minecraft | 6.2 | enkel een geheugenlimiet in `game01/compose.yml` |
| Centrale security headers | 6.5 | niet geconfigureerd |
| Traefik als gekende proxy in Jellyfin | 6.5 | Jellyfin logt het adres van edge01 |
| Accesslog controleren op gevoelige URL's | 6.5 | headers worden gedropt, URL's niet gefilterd |
| Verbruik meten tijdens Jellyfin- en Minecrafttest | 4.1 | enkel toegewezen waarden en losse metingen |
| Jellyfin-aanmelding intrekken na deactivatie | 6.6 | niet getest (issue T-05) |

Overige beperkingen en restrisico's: [risk-register.md](../testing/risk-register.md).

## Vraag aan de docent

Mag er een firewall op de Proxmox-host, zodat alleen de beheerders 8006 en 22 bereiken?
