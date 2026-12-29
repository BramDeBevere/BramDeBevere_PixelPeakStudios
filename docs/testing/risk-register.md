# Risicoregister (stap 029)

## Inventaris (029.1)

| ID | Risico | Bron |
|---|---|---|
| R-01 | Solo-uitvoering en onbeantwoorde docentvragen (scope, deadline, pluginversie, Guest-client) | STATUS.md, stap 001.2 |
| R-02 | Authentik en PostgreSQL op media01 zijn een single point of failure voor de SSO-login van Jellyfin, de kaart en de adminapp | stap 026 |
| R-03 | edge01 is een single point of failure voor Traefik, interne DNS en Tailscale-toegang tot de webdiensten | ip-plan, decisions-log #16 en #17 |
| R-04 | Alle VM's draaien op een Proxmox-host, zonder hoge beschikbaarheid | resource-budget.md |
| R-05 | Geen back-upprocedure ingericht voor de Minecraft-wereld; voor de Authentik-database en Jellyfin-configuratie is er geen beschreven | game01/README.md |
| R-06 | Geen TLS op de webroutes behalve auth.pixelpeak.test: verkeer en sessiecookies zijn onversleuteld op het labpad | decisions-log #44 |
| R-07 | Eigen interne CA: de pc vertrouwt ze niet, certificaat en CA verlopen op 2027-12-10, CA-sleutel enkel op edge01 | STATUS-historiek.md punt 8 |
| R-08 | Na deactivatie in Authentik blijft een lopende Jellyfin-sessie werken | T-05, enrollment-lifecycle.md |
| R-09 | Proxmox-host (8006 en 22) is via het labpad bereikbaar voor een gast | T-01 |
| R-10 | Minecraft-poort 25565 is via het labpad bereikbaar zonder Tailscale | decisions-log #22 en #26 |
| R-11 | Break-glass is een lokaal Jellyfin-beheerdersaccount buiten de centrale identiteit, zonder MFA via Authentik | decisions-log #45 |
| R-12 | Beperkte herleidbaarheid: Jellyfin logt het adres van edge01, een weigering of sessieverwijdering heeft geen eigen auditevent | STATUS-historiek.md punt 11, stap 021.3 en 023.3 |
| R-13 | Jellyfin SSO-plugin van een derde partij op vastgepinde versies, niet door de docent bevestigd, met niet onderzochte meldingen | decisions-log #43, STATUS-historiek.md punt 7 en 10 |
| R-14 | Vastgepinde images en plugin krijgen geen automatische beveiligingsupdates | decisions-log #21, #30, #40 |
| R-15 | Secrets (.env-bestanden, wachtwoorden, TOTP-seed) staan enkel lokaal of bij de student: bij verlies is herstel moeilijk | runbook, break-glass.md |
| R-16 | authentik_host van de outpost is via een directe SQL-update gezet en zo niet reproduceerbaar uit de configuratie | decisions-log #46 |
| R-17 | dnsmasq-lab en dnsmasq-ts botsen op hetzelfde pidbestand bij gelijktijdige herstart | STATUS-historiek.md punt 1 |
| R-18 | Niet alle paden zijn getest, onder meer het Tailscale-pad naar admin.pixelpeak.test | STATUS.md |

## Beoordeling (029.2)

Schaal: laag, middel, hoog. De inschatting geldt voor dit labproject. "Voorstel" is niet uitgevoerd.

| ID | Impact | Kans | Keuze | Bestaande maatregel of voorstel |
|---|---|---|---|---|
| R-01 | middel | hoog | beperken | Aannames staan gedocumenteerd. Voorstel: vragen aan de docent sturen |
| R-02 | hoog | middel | aanvaarden | Fail-closed getest (stap 026), break-glass voor Jellyfin. Voorstel productie: redundante IdP en database |
| R-03 | hoog | laag | aanvaarden | Configuratie staat in Git. Voorstel productie: tweede proxy en DNS |
| R-04 | hoog | laag | aanvaarden | Opgelegd door het labbudget. Voorstel productie: cluster met minstens drie nodes |
| R-05 | hoog | middel | beperken | Voorstel: periodieke back-up buiten de host met een geteste restore |
| R-06 | hoog | laag | aanvaarden | Tailscale versleutelt het VPN-pad, het labpad niet. Voorstel: TLS op alle routes |
| R-07 | middel | laag | aanvaarden | Sleutels buiten Git. Voorstel: CA vertrouwen op clients en vernieuwen voor 2027-12-10 |
| R-08 | middel | middel | beperken | Voorstel: bij offboarding ook de Jellyfin-aanmelding intrekken (nog niet getest) |
| R-09 | middel | middel | aanvaarden | Login vereist. Voorstel: in overleg met de docent een firewall op de Proxmox-host |
| R-10 | laag | middel | aanvaarden | Online-mode en whitelist actief, RCON dicht |
| R-11 | hoog | laag | aanvaarden | Wachtwoord enkel bij de student, poort 8096 enkel bereikbaar vanaf edge01 |
| R-12 | middel | hoog | aanvaarden | Authentik-events bewaren de logins. Voorstel: trusted proxy in Jellyfin en centrale logging |
| R-13 | middel | middel | aanvaarden | Versie vastgepind en login getest. Voorstel: meldingen onderzoeken, bevestiging docent |
| R-14 | middel | middel | beperken | Vaste versies geven reproduceerbaarheid. Voorstel: maandelijks updates nakijken en testen |
| R-15 | hoog | laag | beperken | Niet in Git, rechten 600 op de .env van media01. Voorstel: wachtwoordkluis met back-up |
| R-16 | middel | laag | aanvaarden | Vastgelegd in decisions-log #46. Voorstel: via de interface of een blueprint beheren |
| R-17 | laag | middel | aanvaarden | systemd herstart de tweede instantie vanzelf. Voorstel: eigen pid-file per instantie |
| R-18 | middel | laag | aanvaarden | De verplichte tests staan in acceptance-tests.md. Voorstel: resterende paden testen |

## Grootste restrisico's

1. R-05: er is geen back-up, dus dataverlies is blijvend.
2. R-02: uitval van Authentik blokkeert alle SSO-logins.
3. R-08: een gedeactiveerde gebruiker kan in een lopende Jellyfin-sessie blijven kijken.

De uitzondering op SEC-01 voor poort 25565 (zones-access-matrix.md) is herbekeken als R-10 en blijft aanvaard.
