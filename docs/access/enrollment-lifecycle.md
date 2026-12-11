# Enrollment en lifecycle

Status op 2026-12-10 (nacht): stap 021 afgerond (021.1, 021.2 en 021.3). Eis: opdracht 6.6. Bewijs: `docs/operations/installation-runbook.md` sectie 19, 21, 22 en 23, beslissingen #35, #37, #38 en #39 in de decisions-log.

## Toestandsketen

```text
uitgenodigd -> pending -> goedgekeurde groep(en) -> gedeactiveerd
```

## Overgangen

| Overgang | Wie voert ze uit | Auditevent (Events > Logs) | Toegang voor | Toegang na | Status |
|---|---|---|---|---|---|
| niets -> uitgenodigd | IT-beheerder, nu `akadmin`, via Directory > Invitations | Model created (de uitnodiging), gezien | geen account | geen account, enkel een eenmalige en kort geldige link bij de kandidaat | Getest (IAM-03) |
| uitgenodigd -> pending | de kandidaat zelf, via de flow `pp-enrollment` | Invitation used, Model deleted (de uitnodiging ruimt zichzelf op), Model created, Model updated, User was written to, alle gezien | geen account | inactief account in `pp-pending-players`, kan niet inloggen, geen applicaties, geen beheer | Getest (IAM-03, IAM-05 gedeeltelijk) |
| pending -> goedgekeurde groep(en) | IT-beheerder (`akadmin`) in twee handelingen: eerst het account activeren (Directory > Users), daarna de groep toekennen (Directory > Groups, groep openen, gebruiker toevoegen) | 1. Model updated, model user, PATCH `/api/v3/core/users/<id>/` (activeren). 2. Model updated, model group, POST `/api/v3/core/groups/<groep-uuid>/add_user/` (groep toekennen). Beide gezien op 2026-12-09, zie sectie Echte auditevents | inactief, geen toegang | actief, enkel de toegekende groep(en). Tailscale-groep en whitelist apart | Getest (021.1), IAM-06 gedeeltelijk |
| goedgekeurde groep(en) -> gedeactiveerd | IT-beheerder: account op inactief zetten, groepen weghalen, Tailscale en whitelist apart intrekken, sessies onderzoeken | Account deactiveren: Model updated, model user, PATCH `/api/v3/core/users/<id>/` (gezien, het event toont niet welk veld veranderde). Groep weghalen: Model updated, model group, POST `/api/v3/core/groups/<groep-uuid>/remove_user/` (gezien in 021.2). Een poging tot inloggen daarna: Failed login | toegang volgens de groepen | geen login meer | Deactiveren getest (021.1, Failed login ook gezien in 020.4). Groepen weghalen, Tailscale en whitelist getest (021.2), sessies getest in 021.3 (sectie Sessies hieronder) |

## Geweigerde uitnodigingen (IAM-04)

Een hergebruikte link, een verzonnen token en een verlopen uitnodiging geven alle drie Aanvraag is geweigerd en maken geen account aan (runbook sectie 19).

## Wat Authentik-groepen niet geven

Authentik-groepen geven geen Minecraft-netwerktoegang. Die komt uit de Tailscale-groep `group:minecraft-players` en de Minecraft-whitelist, apart toegekend en apart ingetrokken (eis 6.6 punt 6 en 7).

## Echte auditevents (stap 021.1, 2026-12-09)

Gezien in Events > Logs en bevestigd met een query op de tabel `authentik_events_event` in de database (runbook sectie 21). Tijden zijn lokale tijd (Europe/Brussels). Account: `nietmijnpp01`, gebruiker 13.

| Tijd | Handeling van `akadmin` | Event | Pad |
|---|---|---|---|
| 22:32:06 | Account activeren | Model updated, model user | PATCH `/api/v3/core/users/13/` |
| 22:32:46 | Groep `pp-media-users` toekennen | Model updated, model group | POST `/api/v3/core/groups/<groep-uuid>/add_user/` |
| 22:34:37 | Account weer deactiveren | Model updated, model user | PATCH `/api/v3/core/users/13/` |

Eindstand om 22:34 (databasecontrole): `is_active` = f, groepen `pp-media-users` en `pp-pending-players`.

Eerdere reeks uit 020.4, zelfde patroon: PATCH op gebruiker 13 om 21:57:45, 22:00:49, 22:03:52 en 22:09:42, met Login om 21:58:05, 21:59:05, 22:00:18 en 22:04:00 en een Failed login om 22:02:03 (na de tweede PATCH). Dat past bij activeren, deactiveren, opnieuw activeren en deactiveren, maar daar is het afgeleid en niet op het moment zelf genoteerd.

Wat de events laten zien:

- Een gelukte login is een eigen event (Login), een mislukte ook (Failed login).
- Een groep toekennen staat als Model updated op de groep (pad `.../add_user/`), niet op de gebruiker.
- Een wijziging van een gebruiker is een PATCH op `/api/v3/core/users/<id>/`. Het event noemt `akadmin` als uitvoerder.

Beperkingen:

1. Het event van een gebruikerswijziging bevat enkel `model` en `http_request`, geen diff. Dat het om activeren of deactiveren gaat, volgt uit de handeling van de student op dat moment (22:32:06 en 22:34:37) en uit `is_active` voor en na, niet uit het event zelf.
2. De student kon `nietmijnpp01` pas aan de groep toevoegen nadat het account actief was. Dat de lijst enkel actieve gebruikers toont is ⚠ niet apart getest.
3. Het Client IP in de events is nog `172.20.0.1` (zie runbook sectie 19), dus de bron van de beheerhandeling is niet herleidbaar.
4. Bij goedkeuren blijft `pp-pending-players` staan naast de nieuwe groep. ⚠ Of de beheerder die groep bij goedkeuren moet weghalen, staat niet in eis 6.6 punt 5 ("alleen de noodzakelijke groep of groepen"). Beslist in 021.2: bij goedkeuren verdwijnt `pp-pending-players` (beslissing #37).

## Offboarding (stap 021.2, 2026-12-10)

Drie lagen, apart ingetrokken en apart bewezen (runbook sectie 22, beslissingen #37 en #38):

| Laag | Handeling door de IT-beheerder | Auditevent of bewijs | Effect |
|---|---|---|---|
| Authentik-groepen | Groep weghalen bij de gebruiker (Directory > Users, de gebruiker, tabblad voor groepen) | Model updated, model group, POST `/api/v3/core/groups/<groep-uuid>/remove_user/`, een event per groep, zonder diff (gezien 22:45:59 en 22:46:44) | account zonder groepen, nog altijd inactief |
| Tailscale-groep | Identiteit uit `group:minecraft-players` halen in de policy (Tailscale-console) en de policytest van die identiteit meepassen | Policy opgeslagen om 22:50, de ingebouwde tests slagen | `game01` verdwijnt uit `tailscale status`, 25565 False |
| Minecraft-whitelist | Naam uit `MC_WHITELIST` in `game01/.env` halen en de container opnieuw aanmaken (RCON staat uit en `OVERRIDE_WHITELIST` schrijft de lijst bij elke start opnieuw) | `whitelist.json` zonder de naam, join geeft You are not white-listed on this server! | speler geweigerd, ook als het netwerk open is |

Beslist: bij goedkeuren verdwijnt `pp-pending-players` (beslissing #37). Testsubject voor Tailscale en whitelist was de eigen speler, want `nietmijnpp01` heeft daar geen rechten (beslissing #38). Alles is daarna hersteld en opnieuw bewezen.

## Sessies (stap 021.3, 2026-12-10)

Getest met `pp-test-media` (runbook sectie 23, beslissing #39): een lopende sessie in een incognitovenster en een nieuwe loginpoging, na deactivatie door `akadmin`.

| Situatie | Wat gebeurt er | Bewijs |
|---|---|---|
| Lopende sessie bij deactivatie | De sessie verdwijnt uit de database tussen de PATCH (00:35:29) en de volgende controle (00:35:59): 1 sessie voor, 0 erna. De browser keert terug naar het inlogscherm. | sessietabellen, waarneming van de student |
| Nieuwe login na deactivatie | Geweigerd, event `login_failed` (00:37:22) | Events > Logs, tabel `authentik_events_event` |
| Heractivatie | De oude sessie komt niet terug, een nieuwe login geeft een nieuwe sessie (`baabc1f5` tegenover `b9d8f349`) | sessietabellen |

Wat dit voor de lifecycle betekent: deactiveren in Authentik beeindigt zowel een lopende als een nieuwe Authentik-sessie. Het verdwijnen van de sessie laat geen eigen auditevent achter, dus in Events > Logs staat enkel de PATCH op de gebruiker.

Beperkingen:

1. Enkel Authentik-sessies zijn onderzocht. Sessies en tokens in Jellyfin en in de forward-authoutpost volgen in 023.5, 024 en 026.
2. Dat de sessie door de deactivatie verdwijnt, volgt uit de timing en niet uit een event ⚠.
3. Of het weghalen van een groep een lopende sessie raakt, is niet getest ⚠.

## Stap 021 afgerond

021.1, 021.2 en 021.3 zijn gedaan. IAM-06 is voor het Authentik-deel bewezen (groepen, Tailscale-groep, whitelist en sessies). Het volledige bewijs met sessies in Jellyfin en de forward auth volgt in 023.5, 024, 025 en 026, de testmatrix in 027.

## Sessies in Jellyfin (stap 023.5, 2026-12-10)

Deactiveren in Authentik weigert een nieuwe login en verwijdert de Authentik-sessies, maar een lopende Jellyfin-sessie blijft werken: de video bleef spelen en de aanmelding stond nog in de Jellyfin-tabel `Devices`. Bij offboarding hoort daarom ook het intrekken van de Jellyfin-aanmelding van die gebruiker (Dashboard van Jellyfin, deel Apparaten). ⚠ Dat intrekken is niet getest. Bewijs: runbook sectie 31.
