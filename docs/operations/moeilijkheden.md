# Moeilijkheden die we tegenkwamen

Korte en simpele lijst. Per punt: wat gebeurde er, en wat was de oplossing. Voor het procesdossier (stap 031) en het incidentrapport (stap 028). Nieuwe punten onderaan toevoegen.

## Stap 014 en 018: backendisolatie

- **Probleem:** een firewallregel op poort 8081 werkte niet.
- **Oorzaak:** Docker verandert de poort (DNAT) voor de DOCKER-USER-keten. Daarna blokkeerde de regel ook de antwoordpakketten van de container.
- **Oplossing:** `--ctorigdstport` in plaats van `--dport`, en `--ctdir ORIGINAL` bij de DROP-regel. Zie decisions-log #19 en #20 en runbook sectie 12.

## PowerShell-scripts die bestanden aanpassen (2026-12-07)

- **Probleem:** een eigen functie `Rd` werd overruled door de ingebouwde alias en maakte zeven bestanden leeg. Ook verknoeide `Get-Content` zonder encoding de accenten.
- **Oplossing:** geen functienamen die op aliassen lijken, en altijd `[System.IO.File]::ReadAllText` en `WriteAllText` met UTF-8 zonder BOM. Zie START.md sectie 3.

## Stap 019: Authentik en PostgreSQL

- **STATUS.md liep achter:** zei dat 019.1 nog moest, terwijl die al klaar was. Oplossing: STATUS.md bijwerken na elke tussenstand.
- **Versie niet gecontroleerd:** de officiele Authentik-compose was niet op te halen. De versie 2026.8.5 komt uit de GitHub-releasepagina. De pull en de start slaagden wel. Zie decisions-log #30.
- **Worker gaf fouten bij de eerste start:** `authentik_tasks_workerstatus does not exist` en `unhealthy`. Oorzaak: de server was nog de databasemigraties aan het uitvoeren. Oplossing: ongeveer 5 minuten wachten, daarna alles `healthy`. Zie decisions-log #31.
- **`5432/tcp` in `docker compose ps`:** lijkt een gepubliceerde poort, maar is enkel de interne poort van het image. Op de host staat niets (controle met `ss -tuln`).
- **Setup-pad werd geweigerd:** `/if/flow/initial-setup/` gaf Aanvraag is geweigerd. De root-URL `http://localhost:9000/` werkte wel.
- **`is_superuser` bestaat niet op de gebruiker:** deze Authentik-versie bewaart het op de groep. Controle via `authentik_core_group`.

## Stap 020.2: testidentiteiten in Authentik

- **Groep niet te kiezen bij het aanmaken:** het formulier voor een nieuwe gebruiker heeft geen groepenveld. Oplossing: de gebruiker eerst aanmaken en de groep achteraf toevoegen via het tabblad voor groepen van de gebruiker.
- **Tabelnaam gegokt en fout:** de AI vermoedde een tabel authentik_core_user_ak_groups, maar de koppeltabel heet authentik_core_user_groups. Oplossing: eerst de tabellen opsommen met \dt authentik_core_* en pas daarna de query schrijven. Zie runbook sectie 18.
- **.ps1-bestand als download was onhandig:** de student wil geen .ps1-bestanden meer. Oplossing: een groot PowerShell-commando in een scriptblok. Zie START.md sectie 3.

## Stap 020.3 en 020.4: enrollmentflow

- **Probleem:** de eerste testregistratie crashte met AnonymousUser en group_attributes.
- **Oorzaak:** de Prompt Stage had bij Validation Policies 15 policies voorgeselecteerd. Oplossing: de selectie leegmaken (0 items) en opslaan. Zie decisions-log #35 en runbook sectie 19.
- **Ongeldig wachtwoord bij inloggen:** geen fout. Het nieuwe account is bewust inactief, dus inloggen kan niet tot een beheerder het activeert.
- **Controlequery gaf 0 rijen:** er werd op een andere gebruikersnaam gezocht dan de student had ingevuld. Eerst de echte naam nagaan (Directory > Users).

## Stap 020.5: bewijs voor pp-playtesters

- **Verwacht 0 bindings, werkelijk 12:** de telling van policy-bindings gaf 12 terwijl er geen applicaties zijn. Oplossing: eerst de kolommen bekijken en tellen per type: 0 aan een groep, 0 aan een gebruiker, 12 enkel aan een policy. Waaraan die 12 hangen is niet onderzocht.
- **Fout IP in een AI-bericht:** de SSH-regel noemde eerst het adres van edge01 voor media01. Direct gecorrigeerd: media01 is 10.20.27.172.
- **Updatecommando stopte met Anker niet gevonden:** STATUS.md heeft gemengde regeleindes (12 CRLF, de rest LF), het eerste commando ging uit van een uniform regeleinde en sneed een kop weg. Er was niets weggeschreven. Oplossing: het regeleinde per regel bepalen. De regeleindes van STATUS.md zijn niet gelijkgetrokken.

## Stap 021.1: auditevents opzoeken

- **Probleem:** de eerste databasequery op nietmijnpp01 miste de zes Model updated-events van akadmin, omdat in die events enkel de weergavenaam (Niet Mijn) staat en niet de gebruikersnaam. Oplossing: filteren op akadmin en per event de HTTP-methode en het pad tonen (users/13 is nietmijnpp01).
- **Beperking:** het event van een gebruikerswijziging bevat geen diff, dus activeren of deactiveren volgt uit de volgorde en de logins, niet uit het event zelf.

## Stap 021.2: offboarding

- **Probleem:** de join gaf connection timed out en liet geen regel in de serverlog achter, terwijl de whitelist al was ingetrokken.
- **Oorzaak:** het serveradres `game.pixelpeak.test` wijst voor het Tailscale-profiel naar `100.68.78.106`, en dat pad was net dichtgezet. Het was dus een netwerkweigering, geen whitelistweigering.
- **Oplossing:** voor de whitelisttest het labadres `10.20.27.173` gebruiken, dan staat de weigering You are not white-listed on this server! wel in de log.
- **Aandachtspunt:** de melding heet white-listed met koppelteken. Filter de serverlog daarom op de spelersnaam en niet op het woord whitelist.

## Stap 021.3: sessies na deactivatie

- **Probleem:** de student logde opnieuw in voordat de sessies geteld waren, dus de telling (1 sessie) liet niet zien of de oude sessie was teruggekomen. Oplossing: de sessie-id vergelijken, `baabc1f5` is een ander id dan de oude `b9d8f349`.
- **Beperking:** het verdwijnen van de sessie laat geen eigen auditevent achter, dus het bewijs komt uit de sessietabel en niet uit Events > Logs.

## Stap 022.4: controle op ffmpeg

- **Probleem:** de eerste controle op transcoding (`ps aux | grep -c "[f]fmpeg"` in de container) gaf `0`, maar `ps` bestaat niet in de Jellyfin-image: het resultaat kwam uit een mislukte opdracht.
- **Oplossing:** `pgrep -a ffmpeg` op de VM zelf (de containerprocessen zijn daar zichtbaar), tijdens het afspelen: geen proces, `exitcode=1`. Controleer eerst of een controlecommando in de container wel bestaat voor je zijn uitvoer als bewijs gebruikt.

## Stap 024.1: adminapp starten

- **Probleem:** de container herstartte voortdurend met Permission denied op /app/app.py.
- **Oorzaak en oplossing:** scp -r maakte de map ~/media01/adminapp aan met rechten 700 en de container draait als gebruiker 65534. Oplossing: chmod 755 op de map en de container opnieuw aanmaken met up -d --force-recreate.
- **Probleem:** een pc-commando (curl.exe) werd op media01 uitgevoerd, waardoor de voor-meting van poort 8083 ontbrak. Oplossing: de na-test (positief en negatief, ook na herstart) volstaat als bewijs; plak commandos per machine apart.
- **Probleem:** na een herstart van de pc gaf join.pixelpeak.test vanaf de pc geen uitvoer. Oorzaak: Tailscale stond uit. Controleer bij een lege uitvoer eerst tailscale status.

## Stap 023.1: SSO-plugin en Authentik-route

- **Probleem:** de providernaam in Authentik was per ongeluk `pp-jellyfind` (typfout) en de redirect-URI stond dubbel in de lijst. Oplossing: de naam aangepast via Edit. De dubbele, identieke strikte regel kon niet verwijderd worden en is aanvaard, nog op te ruimen.
- **Probleem:** `git diff` opende de pager (scherm met ~). Oplossing: q indrukken, of `git --no-pager diff` gebruiken.

## Stap 023.2: Jellyfin-login via Authentik en TLS

- **Probleem:** de SSO-instellingen kwamen onder een lege providernaam terecht (het formulier toonde lege velden). **Oplossing:** eerst in de keuzelijst `authentik` kiezen en op Load Provider klikken, daarna pas wijzigen en opslaan. Het lege item bleef bestaan.
- **Probleem:** de login gaf Error processing request (`HTTPS required`), ook met Disable OpenID HTTPS Discovery aan. **Oplossing:** TLS voor `auth.pixelpeak.test` met een eigen interne CA en een CA-bundel voor Jellyfin (beslissing #44).
- **Probleem:** de nieuwe SSO-gebruiker zag een lege lijst (Vraag een beheerder om een bibliotheek aan te maken). **Oorzaak en oplossing:** de plugin geeft nieuwe gebruikers geen maprechten en herschrijft ze niet voor bestaande gebruikers. Map `pp-testmedia` aanvinken onder Enabled Folders, de Jellyfin-gebruiker verwijderen en opnieuw inloggen.
- **Probleem:** de live `compose.yml` van Traefik op edge01 (map `/home/bram/traefik`) week af van de repo (docker.sock-mount). **Oplossing:** de repo-versie met de certificatenmount uitgerold; vergelijk live en repo vooraf met `diff`.
- **Probleem:** een SQL-query gaf een kolomfout (de kolom `expression` staat in de tabel van de property mappings) en de verwachte secretlengte (140 uit 023.1) kwam uit een andere meetmethode dan het commando (152). **Oplossing:** query aangepast; 152 is de juiste uitgangswaarde (128 tekens plus 24).

## Stap 023.3: auditevents

- **Probleem:** de weigering van pp-test-playtester stond niet als event in Events > Logs. **Oplossing:** vergelijken met een geslaagde login: geen authorize_application en in de serverlog authorize 200 zonder token-aanvraag, tegenover 302 met token en userinfo.

## Stap 023.4: break-glassaccount

- **Probleem:** op media01 bestaat het commando sqlite3 niet, dus de Jellyfin-database was niet rechtstreeks te lezen. **Oplossing:** een kopie van jellyfin.db in een map die enkel root leest, alleen-lezen opgevraagd met python3, daarna de kopie verwijderd.

## Stap 024.3: TOTP

- **Probleem:** in de gebruikersinstellingen heet het tabblad Credentials (met kopje MFA-apparaten en knop Inschrijven), niet MFA Devices. **Oplossing:** via Credentials > Inschrijven het TOTP-apparaat aangemaakt.
- **Probleem:** de adminapp-log gaf na de test geen regel voor pp-test-itadmin. **Oplossing:** geen, onverklaard; het bewijs komt uit de Authentik-events (runbook sectie 34).

## Stap 024.4: header-spoofing

- **Probleem:** de adminapp-log bleef opnieuw leeg. **Oplossing:** geen, onverklaard; het bewijs is de getoonde headertabel (runbook sectie 35).


- 2026-12-22: `pp-test-playtester` kreeg Ongeldig wachtwoord bij de kaarttest. Opgelost door een nieuw wachtwoord te zetten; oorzaak niet onderzocht.
- 2026-12-22 (026): de break-glasstest moest overgedaan worden omdat Authentik al herstart was voor de login. Oplossing: pas starten na de controle, en het bewijs uit Jellyfin Activiteit halen omdat `docker logs` niets toonde.
- 2026-12-22 (027): Proxmox leek bereikbaar als Staff omdat de NetBird-tunnel (wt0) nog aan stond. Oplossing: netbird down, route controleren, opnieuw testen.
