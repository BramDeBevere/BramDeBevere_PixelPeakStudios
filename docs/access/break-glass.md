# Break-glassaccount (Jellyfin)

Status op 2026-12-10 (stap 023.4). Eis: opdracht 6.8. Bewijs: `docs/operations/installation-runbook.md` sectie 30, beslissing #45 in de decisions-log. Dit document bevat bewust **geen wachtwoord**.

## Wat het is

| Eigenschap | Waarde |
|---|---|
| Account | `pp-jf-admin` |
| Waar | Jellyfin op media01 (10.20.27.172). Lokaal account (provider DefaultAuthenticationProvider), dus geen Authentik-gebruiker en geen lid van een Authentik-groep |
| Rechten | Jellyfin-beheerder (het Controlepaneel is bereikbaar). Het is het enige account met dat recht: de SSO-gebruiker `pp-test-media` heeft het niet en Admin Roles in de SSO-plugin staat leeg (runbook sectie 28 en 30) |
| Wachtwoord | enkel bij de student, nooit in de repo, een chat, een screenshot of een logboek. Volgens de student een labwachtwoord dat nergens anders wordt gebruikt (bevestigd op 2026-12-10) |

## Waarom dit account (beslissing #45)

Het account bestond al, is lokaal en werkt dus ook als Authentik of de SSO-koppeling uitvalt, en er komt geen extra geheim bij. Nadeel, bewust aanvaard: het is ook de dagelijkse beheerder van Jellyfin, dus gebruik als noodaccount is minder duidelijk herkenbaar dan bij een apart account dat enkel in nood wordt gebruikt.

## Wanneer gebruiken

- Authentik of de SSO-koppeling werkt niet en een beheerder moet toch in Jellyfin.
- Voor beheer van Jellyfin. Niet om media te bekijken en niet door spelers of gewone gebruikers: die loggen in via Authentik.

## Hoe herken je gebruik

- Jellyfin, Controlepaneel, blok Activiteit: `pp-jf-admin successfully authenticated`, met tijd en bronadres (gezien: 10.21.2.100).
- Jellyfin-log op media01 (tijden in UTC): `sudo docker logs jellyfin 2>&1 | grep "pp-jf-admin"` toont `Authentication request for pp-jf-admin has succeeded.`
- Er is geen Authentik-event, want de login loopt niet via Authentik (0 treffers in de serverlog van Authentik).
- ⚠ De tekst van een mislukte lokale login is niet gezien.

## Hoe log je in

Vandaag rechtstreeks via `http://10.20.27.172:8096` (labpad). ⚠ Na 023.6 (backendisolatie van poort 8096) bereikt de pc die poort niet meer, dan moet dit opnieuw getest worden via `http://jellyfin.pixelpeak.test` (Traefik).

## Wat bewezen is en wat niet

- Bewezen (2026-12-10): lokale provider, wachtwoord ingesteld, beheerrechten, login slaagt zonder Authentik, gebruik is terug te vinden in Jellyfin (runbook sectie 30).
- Niet bewezen: het gedrag tijdens een echte uitval van Authentik (stap 026), de login na 023.6, het lockoutgedrag bij mislukte pogingen.

## Onderhoud

Controleer voor de verdediging opnieuw dat `pp-jf-admin` het enige account met beheerrechten is (controle in runbook sectie 30) en dat het wachtwoord nergens in de repo staat.
