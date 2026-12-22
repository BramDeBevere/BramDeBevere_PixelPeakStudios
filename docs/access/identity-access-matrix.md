# Identiteits- en toegangsmatrix (Authentik)

Status op 2026-12-09 (stap 020 afgerond). Dit document koppelt elke Authentik-groep en elke testidentiteit aan wat ze mag, waar dat wordt afgedwongen en welke test het bewijst. Wat nog niet bewezen is, staat er eerlijk bij. Namen en uitleg: `docs/access/authentik-namen.md`. Bewijs: `docs/operations/installation-runbook.md` sectie 17 tot en met 20. Eisen: opdracht 6.6, 6.8, 6.9 en 6.10.

## Hoe lees je deze matrix

Authentik-groepen regelen enkel de toegang tot webdiensten achter Authentik (Jellyfin, wereldkaart, adminapp). Ze geven nooit netwerktoegang (Tailscale), Minecraft-toegang (Tailscale-groep `group:minecraft-players` plus de Minecraft-whitelist) of SSH. Die worden apart toegekend.

## Groepen

| Groep | Mag (bedoeld) | Mag nooit | Afdwinging | Test-ID's | Bewijsstatus op 2026-12-09 |
|---|---|---|---|---|---|
| `pp-pending-players` | niets | Jellyfin, kaart, Minecraft, beheer | Account is inactief tot een IT-beheerder het activeert, geen applicatie gebonden | IAM-05 | Bewezen voor inloggen (inactief) en beheer (runbook sectie 19). Jellyfin, kaart en adminapp geweigerd op 2026-12-22 (runbook sectie 43); Minecraft niet met dit account getest |
| `pp-playtesters` | Minecraft-playtester (de toelating zelf loopt via de Tailscale-groep en de whitelist, niet via deze groep) | Jellyfin, kaart, beheer | Geen enkele applicatie is aan deze groep gebonden | JEL-02, MAP-02, MC-01 | JEL-02 bewezen op 2026-12-10: Authentik weigert `pp-test-playtester` voor `pp-jellyfin` (Toestemming geweigerd), er is geen Jellyfin-gebruiker aangemaakt. De weigering komt van de binding; de rolcontrole in de plugin is niet apart getest. MAP-02 bewezen op 2026-12-22 (runbook sectie 38) |
| `pp-map-viewers` | wereldkaart op `map.pixelpeak.test` | Jellyfin, Minecraft, beheer | Traefik forward auth met Authentik-outpost op edge01 (stap 025) | MAP-01, MAP-02, MAP-03 | Forward auth gebouwd in 025.1 (runbook sectie 37), MAP-01 en MAP-02 bewezen op 2026-12-22 (runbook sectie 38). MAP-03 volledig bewezen (runbook sectie 15 en 39). Het netwerkdeel van MAP-03 is bewezen (runbook sectie 15) |
| `pp-media-users` | Jellyfin | kaart, Minecraft, beheer | Authentik-binding van applicatie `pp-jellyfin` aan deze groep (023.2) plus rolcontrole in de Jellyfin SSO-plugin (Roles `pp-media-users`, Role Claim `groups`) | JEL-01, JEL-02 | JEL-01 bewezen op 2026-12-10: login via Authentik, enkel bibliotheek `pp-testmedia`, afspelen gelukt (runbook sectie 28). Logout, sessies en audit volgen in 023.3 en 023.5. De pluginversie is een aanname, de docent moet bevestigen |
| `pp-it-admins` | adminapp op `admin.pixelpeak.test`, met TOTP | Beheer van Authentik zelf (is_superuser staat uit), automatische Jellyfin- of kaarttoegang | Forward auth plus TOTP (stap 024) | IAM-01, IAM-02 | Gebouwd en getest in 024.2 en 024.3 (runbook sectie 33 en 34); spoofing en fail-closed getest in 024.4 en 024.5 (runbook sectie 35 en 36). is_superuser = f is bewezen (runbook sectie 17) |

Opmerking: eis 6.10 laat ook `pp-it-admins` toe op de kaart, indien gemotiveerd. Beslist in 025.1: enkel `pp-map-viewers` (decisions-log #48).

## Testidentiteiten

Alle vijf zijn Internal User en hebben intussen een wachtwoord, enkel bij de student (decisions-log #33 en #39).

| Gebruiker | Groep | Bewijst | Test-ID's |
|---|---|---|---|
| `pp-test-pending` | `pp-pending-players` | pending-rechten: niets | IAM-05 |
| `pp-test-playtester` | `pp-playtesters` | playtester-lidmaatschap op zichzelf geeft geen kaart- of Jellyfin-toegang | JEL-02, MAP-02 |
| `pp-test-media` | `pp-media-users` | Jellyfin-toegang | JEL-01 |
| `pp-test-map` | `pp-map-viewers` | kaarttoegang | MAP-01 |
| `pp-test-itadmin` | `pp-it-admins` | adminapp met TOTP, geen beheer van Authentik | IAM-01 |

Accounts uit de enrollmentflow (`nietmijnpp01`, `pp-demo-candidate11`): inactief, bewaard als bewijs voor IAM-03 en IAM-05. `nietmijnpp01` heeft sinds 021.2 geen groepen meer (decisions-log #37), `pp-demo-candidate11` zit nog in `pp-pending-players` (⚠ niet opnieuw gecontroleerd).

## Lokaal account buiten Authentik (stap 023.4)

`pp-jf-admin` is een lokaal Jellyfin-account en het break-glassaccount van Jellyfin. Het is geen Authentik-gebruiker en zit in geen enkele Authentik-groep, dus Authentik dwingt er niets af. Zie `docs/access/break-glass.md`.

## Bekende beperkingen

1. In de Authentik-events staat als Client IP `::ffff:172.20.0.1` (waarschijnlijk de Docker-gateway). De bron is in de audit daardoor niet herleidbaar tot het IP van de pc. Niet onderzocht.
2. Er bestaan 12 policy-bindings die niet aan een groep of gebruiker hangen. Niet onderzocht.
3. Een applicatie zonder gebonden policies is volgens de uitleg in Authentik zichtbaar voor ingelogde gebruikers. Elke applicatie moet dus expliciet aan een groep gebonden worden (⚠ gedrag nog niet getest).
4. Authentik beeindigt een lopende sessie bij deactivatie van het account (021.3, runbook sectie 23). Sessies en tokens van applicaties (Jellyfin, outpost) zijn apart en nog niet onderzocht (023.5, 024, 026).

## Nog in te vullen

De kolom Bewijsstatus wordt bijgewerkt in de stappen 023, 024 en 025, en de tests komen in de testmatrix (stap 027).
