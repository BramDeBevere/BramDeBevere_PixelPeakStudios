# STAPPENPLAN — PixelPeak Studios (Ch11)

Lees eerst `START.md` en `STATUS.md`. Dit bestand is het volledige stappenplan van begin tot en met de
verdediging, opgedeeld in stappen die elk in ongeveer één chat passen. De regels voor afvinken en blokkeren
staan in `START.md` sectie 4 — volg die strikt.

---

## Afvinklijst (uitvoeringsvolgorde — altijd het eerste niet-afgevinkte nummer doen)

- [x] 001 Scope en toestemming — deadline 3 januari 2027
- [x] 002 Proxmox-basis en IP-plan
- [x] 003 edge01 — VM en baseline
- [x] 004 media01 — VM en baseline
- [x] 005 game01 — VM en baseline
- [x] 006 Tailscale installeren op alle drie VM's
- [x] 007 Tailscale ACL-policy, groepen en tests
- [x] 008 Git-repository opzetten
- [x] 009 Basisdocumentatie committen
- [x] 010 Zones en toegangsregelmatrix
- [x] 011 Split DNS op edge01
- [x] 012 Traefik op edge01
- [x] 013 Uitnodigingspagina + Traefik-route — afgerond 2026-12-07 (013.5 gedaan)
- [x] 014 Backendisolatie media01:8081 (WEB-02)
- [x] 015 Minecraft-server op game01
- [x] 016 Backendisolatie/poortcontrole game01 (RCON, SEC-01/SEC-02) - afgerond 2026-12-07
- [x] 017 Wereldkaartservice op game01 (zonder forward auth) - afgerond 2026-12-08
- [x] 018 Backendisolatie wereldkaart (game01) - afgerond 2026-12-08
- [x] 019 Authentik + PostgreSQL installeren op media01 - afgerond 2026-12-09
- [x] 020 Authentik: groepen, testidentiteiten, enrollmentflow - afgerond 2026-12-09 (020.5 voorlopig bewijs, volledig bewijs in 023 en 025)
- [x] 021 Authentik: lifecycle en audit documenteren - afgerond 2026-12-10 (IAM-06 voor het Authentik-deel, sessies in apps volgen in 023.5, 024 en 026)
- [x] 022 Jellyfin op media01 (zonder OIDC) - afgerond 2026-12-10
- [x] 023 Jellyfin OIDC-koppeling met Authentik — versiekeuze opgelost op 2026-12-10: de student liet de AI de pluginversie kiezen (3.5.2.4, decisions-log #43, aanname, de docent moet nog bevestigen, zie 001.2); 023.1 t.e.m. 023.6 gedaan, afgerond 2026-12-11
- [x] 024 Adminapp + forward auth + TOTP - afgerond 2026-12-22
- [x] 025 Wereldkaart + forward auth + groep - afgerond 2026-12-22
- [x] 026 Fail-closed gedrag testen (FAIL-01) - afgerond 2026-12-22
- [x] 027 Volledige testmatrix invullen (28 tests) - afgerond 2026-12-22 (27 PASS, SEC-01 FAIL, issue T-01)
- [x] 028 Incidentrapport - afgerond 2026-12-22
- [x] 029 Risicoregister - afgerond 2026-12-22
- [x] 030 Architectuurschema - afgerond 2026-12-27
- [x] 031 Procesdossier afwerken - afgerond 2026-12-28
- [x] 034 (bonus) Uitbreidingen sectie 13: 034.4, 034.5, 034.3 en 034.6 — op vraag van de student vóór 032 gezet (2026-12-28)
- [x] 032 Bijdrage- en reflectienota
- [ ] 033 Eindcheck en voorbereiding mondelinge verdediging - GEBLOKKEERD: 033.1 wacht op antwoord docent (SEC-01)

---

## 001 — Scope en toestemming

**Doel:** vastleggen dat solo werken is toegestaan en met welke scope, plus de overige open vragen aan de
docent stellen.
**Voorwaarden:** geen.
**Benodigde bestanden:** `STATUS.md` (lijst open vragen).
**Machine:** geen (communicatie met de docent, geen technisch werk).

- [x] 001.1 Solo-aanpak gedocumenteerd als bewuste aanname (zie decisions-log #11, #10).
- [x] 001.2 Student stuurt de 7 open vragen uit `STATUS.md` naar de docent en verwerkt het antwoord hier en
      in `STATUS.md`/decisions-log. **Keuzes gemaakt op 2026-12-27 (decisions-log #50); deadline: 3 januari 2027.**

**Klaar als:** antwoord van de docent op alle 7 vragen is verwerkt in `STATUS.md` (open vragen verwijderd/
beantwoord) en waar relevant in decisions-log.
**Bewijs/test-ID's:** geen (administratief).
**Bestanden om bij te werken:** `STATUS.md`, `docs/architecture/decisions/decisions-log.md`.

*Dit blokkeert geen van de volgende technische stappen — die zijn gebaseerd op gedocumenteerde, redelijke
aannames. Ga gewoon door met 002 en verder.*

---

## 002 — Proxmox-basis en IP-plan

**Status: afgerond en geverifieerd.** Gateway/DNS gevonden via Proxmox-shell, adresconflictcontrole
uitgevoerd voor het hele groepsblok, IP-plan opgesteld, Debian-ISO gedownload en SHA-512-geverifieerd.
**Bewijs:** `docs/network/ip-plan.md`, `proxmox/vm-inventory.md`.

---

## 003 — edge01: VM en baseline

**Status: afgerond en geverifieerd.** VM aangemaakt (ID 100), Debian 13 geïnstalleerd met vast adres
10.20.27.171/16, sudo/updates/tijdzone/multi-user.target in orde, SSH-sleutel + hardening (negatieve test
`Permission denied (publickey)` geslaagd), Docker CE + Compose via officiële repo, poortinventaris
voor/na gemaakt (geen onverwachte nieuwe poorten).
**Bewijs:** `docs/operations/installation-runbook.md`, `proxmox/vm-inventory.md`, test MGT-01 (SSH-deel).

---

## 004 — media01: VM en baseline

**Status: afgerond en geverifieerd.** Zelfde procedure als edge01, VM-ID 101, adres 10.20.27.172/16,
`--no-install-recommends` gebruikt. Alles getest en in orde.
**Bewijs:** zie boven.

---

## 005 — game01: VM en baseline

**Status: afgerond en geverifieerd.** VM-ID 102, adres 10.20.27.173/16, specs (2 cores, 3584 MB, 12 GB
disk) bevestigd via de Proxmox-webinterface op 2026-12-04.
**Bewijs:** `proxmox/vm-inventory.md`.

---

## 006 — Tailscale installeren op alle drie VM's

**Status: afgerond en geverifieerd.** Tailscale 1.106.3 op alle drie, elk met een eigen tag (`tag:edge`,
`tag:media`, `tag:game`), `--accept-dns=false`, geen subnetroutes/exit node/auth keys. Tags bevestigd via
`tailscale status --json`. Poortinventarissen na Tailscale gemaakt en vergeleken met de baseline (enkel de
verwachte Tailscale-eigen poorten nieuw).
**Bewijs:** `docs/access/tailscale-policy.md`, `proxmox/vm-inventory.md` (Tailscale-IP's).

---

## 007 — Tailscale ACL-policy, groepen en tests

**Status: afgerond en geverifieerd.** Policy met tags/`group:minecraft-players`/grants/tests opgeslagen in
de projectconsole; beide identiteiten (Google + GitHub) goedgekeurd; de ingebouwde positieve/negatieve
`tests`-blok slaagt. Bevestigd door de student op 2026-12-04 (screenshot DNS-pagina, Machines-overzicht).
**Bewijs:** `docs/access/tailscale-policy.md` (volledige policy-JSON).

---

## 008 — Git-repository opzetten

**Status: afgerond en geverifieerd.** Privé-repo op GitHub, lokale kloon met SSH-remote, repo-structuur
volgens opdracht sectie 9 aangemaakt, `.gitignore`/`.env.example`/`README.md` gecommit en gepusht.
**Bewijs:** eerste commit `Init repo: structuur, gitignore, env-example, README` op GitHub.

---

## 009 — Basisdocumentatie committen

**Status: afgerond en geverifieerd.** IP-plan, installatie-runbook, resourcebudget, VM-inventaris en
beslissingenlogboek gecommit en gepusht.
**Bewijs:** zie commits op GitHub; bestanden zelf in `docs/` en `proxmox/`.

---

## 010 — Zones en toegangsregelmatrix

**Status: afgerond en geverifieerd.** Zeven zones (eis 6.3) gedefinieerd en gekoppeld aan de werkelijke
machines/componenten; toegangsregelmatrix met 19 verkeersstromen (ruim boven het minimum van 12), elk met
bron/doel/protocol/actie/reden/enforcement point/test-ID.
**Bewijs:** `docs/network/zones-access-matrix.md`.
**Let op:** deze matrix beschrijft het *ontwerp*; de technische afdwinging van sommige rijen gebeurt pas in
latere stappen (014, 016, 018, 019). Dat is normaal en geen fout.

---

## 011 — Split DNS op edge01

**Doel:** `*.pixelpeak.test` correct laten resolven voor zowel lokale labclients als tailnetgebruikers (eis
6.4, test DNS-01).
**Voorwaarden:** 006 (Tailscale actief op edge01).
**Benodigde bestanden:** `edge01/dns/*`, `docs/access/tailscale-policy.md`.
**Machine:** `edge01`, IP `10.20.27.171`.

- [x] 011.1 `dnsmasq-lab` (luistert op labadres 10.20.27.171) en `dnsmasq-ts` (luistert op `tailscale0`,
      `bind-dynamic`) als aparte systemd-services opgezet.
- [x] 011.2 Tailscale Split DNS geconfigureerd in de projectconsole: nameserver `100.123.3.121`, "Restrict
      to domain" aan, domein `pixelpeak.test`.
- [x] 011.3 Lokale test: `dig @10.20.27.171 <naam>.pixelpeak.test` en `dig @100.123.3.121 <naam>.pixelpeak.test`
      geven respectievelijk `10.20.27.171` en `100.123.3.121` terug (getest met `jellyfin.` en `map.`).
- [x] 011.4 Zelfde test vanaf een echte, aparte tailnetclient: pc `bramlaptop` (Google-identiteit, projecttailnet), `Resolve-DnsName` met en zonder `-Server 100.123.3.121`, 4 van 4 antwoorden 100.123.3.121 (2026-12-06). Bewijs in `docs/access/tailscale-policy.md`.

**Klaar als:** 011.4 ook geslaagd is en gedocumenteerd met bewijs (welk device, welke identiteit, de
`dig`-uitvoer).
**Bewijs/test-ID's:** DNS-01 (gedekt, 2026-12-06).
**Bestanden om bij te werken:** `docs/access/tailscale-policy.md`.

---

## 012 — Traefik op edge01

**Status: afgerond en geverifieerd.** Traefik v3.2 via Compose, static config (`entryPoints`, file-provider,
dashboard uit) en dynamic config (routers/services) in aparte bestanden. Docker-provider uitgeschakeld
(API-versiefout, niet nodig — zie decisions-log #18). Draait, bindt op poort 80/443 op alle interfaces,
geeft correcte 404 bij een onbekende host.
**Bewijs:** `edge01/compose.yml`, `edge01/traefik/traefik.yml`.
**Opgelost in stap 013.5 (2026-12-07), onderstaande tekst is historisch:** `docs/access/reverse-proxy.md` bestaat
nog niet als narratief document — maak dat aan zodra er meerdere routes zijn (zie stap 013.5).

---

## 013 — Uitnodigingspagina (join-page) + Traefik-route

**Doel:** de publieke uitnodigingspagina bouwen (eis 6.7) en bereikbaar maken via Traefik (`join.pixelpeak.test`,
test WEB-01), met een narratief document voor de reverse-proxy-opzet.
**Voorwaarden:** 012.
**Benodigde bestanden:** `media01/compose.yml`, `media01/join-page/html/index.html`,
`edge01/traefik/dynamic.yml`.
**Machine:** `media01` (IP `10.20.27.172`) voor de pagina, `edge01` (IP `10.20.27.171`) voor de route.

- [x] 013.1 Pagina gebouwd op media01 (nginx-container, inhoud gebaseerd op de meegeleverde `index.html` uit
      de opdrachtzip, aangevuld met deelnamevoorwaarden + verwijzing naar gedragsregels + duidelijke,
      afgescheiden CTA voor wie al een uitnodiging heeft — voldoet aan alle punten van eis 6.7).
- [x] 013.2 Traefik dynamic route toegevoegd: `Host(\`join.pixelpeak.test\`)` → `http://10.20.27.172:8081`.
- [x] 013.3 Eerste end-to-end test (Host-header curl op edge01): `200 OK`. **Let op: deze test dateert van
      vóór stap 014 (de firewallregel). Moet opnieuw bevestigd worden.**
- [x] 013.4 Herbevestigd op 2026-12-06: vanaf de pc bramlaptop (tailnetclient, Split DNS) gaf curl.exe -sI http://join.pixelpeak.test/ een 200 OK via Traefik. Test WEB-01 geslaagd, bewijs in docs/operations/installation-runbook.md sectie 12.
- [x] 013.5 `docs/access/reverse-proxy.md` aanmaken: overzicht van alle Traefik-routes (nu alleen join, later
      ook jellyfin/admin/map), static vs dynamic config, en de ontwerpkeuze uit decisions-log #17 (0.0.0.0,
      geen aparte entrypoints).

**Klaar als:** 013.4 en 013.5 beide afgerond zijn. (Afgerond 2026-12-07, commit 0f5fb7b.)
**Bewijs/test-ID's:** WEB-01.
**Bestanden om bij te werken:** `docs/access/reverse-proxy.md` (nieuw), `docs/testing/acceptance-tests.md`
(zodra die bestaat, stap 027).

---

## 014 — Backendisolatie media01:8081 (WEB-02) (afgerond 2026-12-06)

**Doel:** alleen `edge01` (10.20.27.171) mag de backendpoort van de uitnodigingspagina op `media01`
bereiken; elke andere bron moet geweigerd worden (test WEB-02, onderdeel van PRX-01).
**Voorwaarden:** 013.1 (de container moet draaien).
**Benodigde bestanden:** `docs/operations/installation-runbook.md` (sectie 12, het recept staat er al maar
is nog niet volledig werkend), `docs/network/zones-access-matrix.md`.
**Machine:** `media01`, IP `10.20.27.172` (de firewallregels); `edge01` IP `10.20.27.171` en de pc
`bramlaptop` voor de test vanaf twee kanten.

- [x] 014.1 Eerste poging: `iptables -I DOCKER-USER -p tcp --dport 8081 ...` — **mislukt.** Oorzaak
      gevonden: Docker voert DNAT uit vóór de `DOCKER-USER`-keten, dus de zichtbare bestemmingspoort was al
      `80` (de interne containerpoort), niet `8081`. Een rechtstreekse `--dport 8081`-match kan daardoor
      nooit raak schieten.
- [x] 014.2 Fix toegepast: `-m conntrack --ctorigdstport 8081` i.p.v. `--dport 8081` (matcht de
      oorspronkelijke, pre-NAT poort). Regels: `RETURN` voor bron `10.20.27.171`, daarna `DROP` voor de
      rest. Opgeslagen met `iptables-persistent`/`netfilter-persistent save`.
- [x] 014.3 Test ná de fix: vanaf de pc (`bramlaptop`, bron-IP 10.21.2.100) → **correct geweigerd**
      (timeout). Vanaf `edge01` (bron-IP 10.20.27.171, zou moeten mogen) → **ook een timeout**, hoewel de
      teller van de `RETURN`-regel wél opliep (het pakket werd dus herkend als "van edge01", maar de
      verbinding kwam er toch niet door). **Dit is het huidige, onopgeloste probleem.**
- [x] 014.4 **Diagnose uitgevoerd op 2026-12-06 (tcpdump + iptables): de DROP-regel gooide ook de antwoordpakketten van de container weg, zie decisions-log #20.** Oorspronkelijke opdracht: diagnose met `tcpdump` op media01 tijdens een
      test vanaf edge01, plus de FORWARD-keten en de iptables-backend (`nft` vs `legacy`) bekijken. Exacte
      commando's staan in `STATUS.md` onder "Exacte volgende actie" — voer die uit vóór je verder gokt.
      Mogelijke richtingen om te onderzoeken (niet bevestigd, enkel hypothesen):
      - de FORWARD-keten heeft mogelijk een default-DROP-policy en Docker's eigen ACCEPT-regel voor deze
        specifieke port-mapping staat misschien ná het punt waar onze `RETURN` naar terugkeert, of wordt om
        een andere reden niet meer bereikt;
      - mogelijk gebruikt dit systeem `iptables-nft` en interageert de `conntrack`-match anders dan verwacht
        met Docker's eigen, met `nft` gegenereerde regels;
      - controleer ook of de regels na `netfilter-persistent save` niet per ongeluk dubbel of in een andere
        volgorde zijn teruggeladen.
      **Verzin de oorzaak niet — bevestig ze eerst met de tcpdump-uitvoer voor je een fix voorstelt.**
- [x] 014.5 Regels opgeslagen met netfilter-persistent en getest op 2026-12-06, ook na een herstart van media01: edge01 krijgt 200 OK, de pc krijgt een timeout (exitcode 28), join.pixelpeak.test geeft 200 OK via Traefik. Bewijs in docs/operations/installation-runbook.md sectie 12.

**Klaar als:** 014.4 en 014.5 afgerond zijn, met expliciet bewijs voor zowel de positieve (edge01, mag wel)
als de negatieve (pc/elders, mag niet) test.
**Bewijs/test-ID's:** WEB-02, en indirect PRX-01/PRX-03.
**Bestanden om bij te werken:** `docs/operations/installation-runbook.md` (sectie 12 — corrigeer het recept
zodra het werkt, zodat het herbruikbaar is voor stap 016/018/022/024), `docs/architecture/decisions/decisions-log.md`
(nieuwe beslissing met de echte oorzaak en fix), `STATUS.md`.

---

## 015 — Minecraft-server op game01

**Doel:** Minecraft Java-server via Compose op game01, met alle limieten/instellingen uit eis 6.11.
**Voorwaarden:** 005, 006/007 (Tailscale-policy met Minecraft-groep staat al — zie 007).
**Benodigde bestanden:** `docs/architecture/decisions/decisions-log.md`, `docs/access/tailscale-policy.md`.
**Machine:** `game01`, IP `10.20.27.173`.

Deeltaken (nog te plannen in detail bij aanvang van deze stap):
- [x] 015.1 Compose-bestand `game01/compose.yml` met een vanilla- of docent-goedgekeurde Minecraft-image,
      vastgepind op een specifieke, geteste versie (geen `latest`).
- [x] 015.2 EULA expliciet aanvaard, `online-mode=true`, whitelist aan, RCON uit, max. 5 spelers, max. 2 GB
      Java-heap, containerlimiet max. 2,5 GB RAM, beperkte view-/simulation-distance, geen mods.
- [x] 015.3 Persistent volume voor de wereld; herstarttest (wereld blijft behouden).
- [x] 015.4 Poort 25565 **enkel** gepubliceerd op het labadres (10.20.27.173) en bereikbaar via Tailscale
      voor de Minecraft-groep (de Tailscale-grant staat al, zie stap 007) — geen publieke port forwarding.
- [x] 015.5 Minstens één echte verbinding met een gelicentieerde client (of, bij ontbreken daarvan, een
      vooraf met de docent afgesproken alternatief — zie open vraag 6 in `STATUS.md`, mogelijk GEBLOKKEERD).

**Klaar als:** container draait met alle limieten, wereld overleeft een herstart, en minstens de
netwerktests (015.4) geslaagd zijn. De clienttest (015.5) mag apart gemarkeerd worden als GEBLOKKEERD indien
nog geen antwoord van de docent over een licentie/alternatief.
**Bewijs/test-ID's:** VPN-02, VPN-03, MC-01, MC-02.
**Resultaat (afgerond 2026-12-07):** container draait (itzg/minecraft-server:2026.9.2, Minecraft 26.1.2 vanilla, Java 25, 2 GB heap, limiet 2,5 GB), de wereld overleeft `docker compose down` en `up -d`. Poort 25565 staat op alle interfaces van game01, niet enkel op het labadres (decisions-log #22: de oorspronkelijke tekst van 015.4 sloot het Tailscale-pad uit). Bewijs: labpad, VPN-02, VPN-03, MC-01 en het RCON-deel van MC-02 (25575 dicht vanaf de pc; volledige poortcontrole in 016). Details: `docs/operations/installation-runbook.md` sectie 13.
**Bestanden om bij te werken:** `game01/compose.yml`, `game01/minecraft/`, decisions-log.

---

## 016 — Backendisolatie/poortcontrole game01 (afgerond 2026-12-07)

**Doel:** bevestigen dat RCON (25575) dicht is, geen onnodige poorten open staan, en de Guest/Staff-regels
uit de zones-matrix (SEC-01, SEC-02) ook technisch kloppen op game01.
**Voorwaarden:** 014 (werkende firewalltechniek), 015.
**Machine:** `game01`, IP `10.20.27.173`.

- [x] 016.1 Poortinventaris voor/na Minecraft (`sudo ss -tuln`), vergeleken met de bestaande baseline/na-docker/na-tailscale-bestanden op game01: elke nieuwe poort verklaard (Tailscale-eigen poorten na stap 006, poort 25565 na Minecraft). Geen onverwachte poorten.
- [x] 016.2 Bevestigd dat 25575 (RCON) nergens gepubliceerd of bereikbaar is: niet aanwezig in `ss -tuln` op game01 zelf, `Connection refused` vanaf edge01 (labpad), `TcpTestSucceeded False` vanaf de pc via het labpad.
- [x] 016.3 SEC-01/SEC-02 getest: poort 22 (ssh) en 25565 (Minecraft) zijn bereikbaar via het labpad zonder
      Tailscale; 22 is enkel bruikbaar met de juiste SSH-sleutel (MGT-01, al bewezen op alle drie VM's). Geen
      andere managementpoort of interne dienst is bereikbaar op game01. De bewuste labpad-blootstelling van
      25565 is vastgelegd als aanvaard, beperkt risico in decisions-log #26 en verduidelijkt in de matrix.

**Resultaat:** alle drie subtaken afgerond met bewijs, zie `docs/operations/installation-runbook.md` sectie 14.
**Klaar als:** alle drie subtaken getest zijn met bewijs.
**Bewijs/test-ID's:** SEC-01, SEC-02, MC-02 (RCON-deel).
**Bestanden om bij te werken:** `docs/network/zones-access-matrix.md` (test-ID's gekoppeld aan bewijs +
verduidelijking 25565), `docs/operations/installation-runbook.md` (sectie 14), `docs/architecture/decisions/decisions-log.md` (#26), `STATUS.md`.

---

## 017 — Wereldkaartservice op game01 (zonder forward auth) (afgerond 2026-12-08)

**Doel:** een kleine webservice op game01 die een gegenereerde kaart/momentopname van de Minecraft-wereld
toont (eis 6.10), eerst technisch werkend, forward auth volgt in stap 025.
**Voorwaarden:** 015 (er moet een wereld zijn om een kaart van te maken).
**Machine:** `game01`, IP `10.20.27.173`; route op `edge01`, IP `10.20.27.171`.

- [x] 017.1 Methode gekozen en vastgelegd (decisions-log #27): eigen, eenmalig Python-script
      (`game01/world-map/generate_map.py`) leest de bestaande Anvil-regionbestanden rechtstreeks uit via de
      ingebouwde WORLD_SURFACE-heightmap (negeert grotten, geen trage block-scan nodig) en genereert een
      statische PNG van de effectief gegenereerde (verkende) zone. Geen serverplugin, geen continu
      renderproces.
- [x] 017.2 Webcontainer: nginx:1.27-alpine, mem_limit 256m, gebonden enkel op het labadres van game01
      (10.20.27.173:8082). Geen renderer nodig (eenmalig script, geen continu proces, dus de 1 vCPU/1 GB-limiet
      voor een renderer is hier niet van toepassing).
- [x] 017.3 Opslag: de gegenereerde kaart (192x192 PNG) + index.html is 24 KB, ruim onder de limiet van 1 GB.
- [x] 017.4 Traefik dynamic route toegevoegd: `Host(\`map.pixelpeak.test\`)` -> `http://10.20.27.173:8082`
      (nog zonder forward auth, dat is stap 025). Regressietest join.pixelpeak.test blijft 200 OK.

**Resultaat:** kaart zichtbaar via `map.pixelpeak.test` (200 OK, labpad-test vanaf edge01), binnen alle
resourcelimieten uit eis 6.10. Methode, script en voorbeeldkaart: zie `game01/world-map/`.
**Klaar als:** de kaart zichtbaar is via `map.pixelpeak.test` (nog zonder auth-check) en binnen de
resourcelimieten blijft. Behaald.
**Bewijs/test-ID's:** voorbereidend op MAP-01/MAP-02/MAP-03.
**Bestanden om bij te werken:** `game01/world-map/`, `game01/compose.yml`, `edge01/traefik/dynamic.yml`,
`docs/access/reverse-proxy.md`.

---

## 018 — Backendisolatie wereldkaart (game01)

**Doel:** alleen `edge01` mag de kaartbackendpoort op game01 bereiken (test MAP-03, netwerkdeel).
**Voorwaarden:** 014 (werkende firewalltechniek!), 017.
**Machine:** `game01`, IP `10.20.27.173`.

- [x] 018.1 Zelfde techniek als stap 014 (bevestigd werkend, decisions-log #20) toegepast op kaartbackendpoort 8082 op game01: RETURN voor 10.20.27.171, DROP met --ctdir ORIGINAL voor de rest, opgeslagen met netfilter-persistent (iptables-persistent moest op game01 nog geinstalleerd worden).
- [x] 018.2 Getest vanaf edge01 (200 OK) en vanaf de pc bramlaptop (timeout, exitcode 28), voor en na een herstart van game01. Ook map.pixelpeak.test via Traefik (200 OK) en Minecraft 25565 (True) als regressietest.

**Klaar als:** beide testen geslaagd en gedocumenteerd. Behaald.
**Resultaat (afgerond 2026-12-08):** enkel edge01 bereikt game01:8082, de pc krijgt een timeout, ook na herstart van game01. Bewijs: `docs/operations/installation-runbook.md` sectie 15, beslissing: decisions-log #29. MAP-03 is enkel voor het netwerkdeel bewezen, de header-spoofingtest volgt in stap 025.
**Bewijs/test-ID's:** MAP-03 (netwerkdeel; de header-spoofingtest volgt in stap 025).
**Bestanden om bij te werken:** `docs/operations/installation-runbook.md`, `docs/network/zones-access-matrix.md`.

---

## 019 — Authentik + PostgreSQL installeren op media01

**Doel:** Authentik als centrale identity provider, met PostgreSQL, in gescheiden Docker-netwerken (eis 5.3).
**Voorwaarden:** 004.
**Machine:** `media01`, IP `10.20.27.172`.

- [x] 019.1 Drie Docker-netwerken op media01: applicatiecontainers, Authentik server+worker, PostgreSQL
      (enkel gedeeld met de Authentik-componenten die het nodig hebben) — geen databasepoort op de host. Gedaan 2026-12-08: netwerken apps, authentik en db (internal) gedefinieerd in media01/compose.yml; het bewijs met docker network inspect volgt in 019.2, want Compose maakt ongebruikte netwerken niet aan.
- [x] 019.2 Authentik (server + worker) + PostgreSQL via Compose, met `.env` (buiten Git) voor secrets en
      een bijgewerkte `.env.example`.
      Gedeeltelijk gedaan 2026-12-08: compose.yml uitgebreid (postgresql, authentik-server, authentik-worker, geen ports), .env aangemaakt op media01, .env.example bijgewerkt, CONFIG_OK. Afgerond 2026-12-08: pull en up -d geslaagd, authentik-db, authentik-server en authentik-worker (healthy), netwerken bevestigd met docker network inspect (media01-db intern en enkel de drie Authentik-containers), geen hostpoort 5432/9000/9443 (ss -tuln), restart policy unless-stopped. Bewijs: docs/operations/installation-runbook.md sectie 16.
- [x] 019.3 Initiële setup/eerste beheerdersaccount van Authentik, bereikbaarheid intern bevestigen. Gedaan 2026-12-09: authentik-server publiceert tijdelijk enkel 127.0.0.1:9000, eerste beheerder akadmin aangemaakt via SSH-tunnel en http://localhost:9000/ (het pad /if/flow/initial-setup/ gaf Aanvraag is geweigerd), ingelogd op het dashboard, groep authentik Admins is superuser, labadres :9000 geeft geen verbinding. Bewijs: runbook sectie 16.
- [x] 019.4 CPU/geheugenlimieten en restart policy/healthchecks waar zinvol (eis 6.2). Gedaan 2026-12-09: mem_limit en cpus op alle vier de containers, healthchecks bestaan voor database, server en worker, restart policy unless-stopped. Bewijs: runbook sectie 16.

**Klaar als:** Authentik + PostgreSQL draaien, de netwerkscheiding is te bevestigen met `docker network
inspect`, en er is geen databasepoort op de VM-host gepubliceerd.
**Bewijs/test-ID's:** voorbereidend op PRX-03 (DB-deel).
**Bestanden om bij te werken:** `media01/compose.yml` (uitbreiden), `media01/authentik/`, `.env.example`.

---

## 020 — Authentik: groepen, testidentiteiten, enrollmentflow

**Doel:** de vereiste groepen, minstens vijf testidentiteiten, en de volledige invitation-based
enrollmentflow (eis 6.6).
**Voorwaarden:** 019.
**Machine:** `media01` via de Authentik-webinterface (toegankelijk voor de student via browser; voor jou als
AI enkel relevant als er CLI/API-stappen nodig zijn op de VM zelf).

- [x] 020.1 (gedaan 2026-12-09, bewijs: runbook sectie 17) Groepen aanmaken: `pp-pending-players`, `pp-playtesters`, `pp-map-viewers`, `pp-media-users`,
      `pp-it-admins`.
- [x] 020.2 (gedaan 2026-12-09, bewijs: runbook sectie 18) Minstens vijf testidentiteiten (pending, playtester, media, map, IT-admin).
- [x] 020.3 (gedaan 2026-12-09, bewijs: runbook sectie 19) Enrollmentflow bouwen: uitnodiging (eenmalig/kort geldig, nooit een herbruikbare link in Git/
      screenshots) → zelfregistratie → automatisch in `pp-pending-players` zonder rechten → IT-beheerder
      kent nadien pas groepen toe.
- [x] 020.4 (gedaan 2026-12-09, IAM-03 en IAM-04 bewezen, IAM-05 voor zover nu mogelijk, zie runbook sectie 19 en decisions-log #35; het bewijs richting Jellyfin, kaart en adminapp volgt in 023 tot en met 025) Testen: geldige uitnodiging werkt (IAM-03), ongeldige/verlopen/hergebruikte uitnodiging wordt
      geweigerd (IAM-04), een pending-account heeft nog geen enkele toegang (IAM-05).
- [x] 020.5 (gedaan 2026-12-09, voorlopig bewijs: 0 applicaties en 0 groepsbindings, zie runbook sectie 20 en decisions-log #36; de echte weigering volgt in 023.2 en 025.2) Bewijzen dat `pp-playtesters` op zichzelf geen Jellyfin- of kaarttoegang geeft (apart van de
      bedoelde groepen).

**Klaar als:** alle vijf subtaken getest en gedocumenteerd zijn.
**Bewijs/test-ID's:** IAM-03, IAM-04, IAM-05.
**Bestanden om bij te werken:** `docs/access/identity-access-matrix.md` (nieuw), `docs/access/enrollment-lifecycle.md`
(nieuw, zie ook stap 021).

---

## 021 — Authentik: lifecycle en audit documenteren

**Doel:** de lifecycle `uitgenodigd → pending → goedgekeurde groep(en) → gedeactiveerd` volledig
documenteren en testen, inclusief offboarding (eis 6.6 punt 7, test IAM-06).
**Voorwaarden:** 020.
**Machine:** `media01`.

- [x] 021.1 (gedaan 2026-12-09, bewijs: docs/access/enrollment-lifecycle.md sectie Echte auditevents en runbook sectie 21) Per overgang documenteren: wie mag ze uitvoeren, welk audit-event verwacht je, welke
      toegangswijziging hoort erbij.
- [x] 021.2 (gedaan 2026-12-10, bewijs: runbook sectie 22, decisions-log #37 en #38) Offboarding testen: Authentik-groepen, Tailscale Minecraft-groep en Minecraft-whitelist worden
      **apart** ingetrokken (herhaal: Authentik-groepen geven geen Minecraft-netwerktoegang, dat is een
      aparte Tailscale-groep).
- [x] 021.3 (gedaan 2026-12-10, bewijs: runbook sectie 23, decisions-log #39 en docs/access/enrollment-lifecycle.md) Bestaande sessies onderzoeken na deactivatie van een testaccount (zowel een nieuwe als een al
      lopende sessie).

**Klaar als:** alle drie subtaken getest en gedocumenteerd zijn.
**Bewijs/test-ID's:** IAM-06.
**Resultaat (afgerond 2026-12-10):** het deactiveren van `pp-test-media` verwijderde de lopende Authentik-sessie en liet een nieuwe login weigeren (Failed login). Een heractivatie bracht de oude sessie niet terug. Sessies in Jellyfin en de outpost volgen in 023.5, 024 en 026. Bewijs: runbook sectie 23, `docs/access/enrollment-lifecycle.md`, decisions-log #39.
**Bestanden om bij te werken:** `docs/access/enrollment-lifecycle.md`.

---

## 022 — Jellyfin op media01 (zonder OIDC)

**Doel:** Jellyfin technisch werkend krijgen (container, limieten, library), OIDC-koppeling volgt in 023.
**Voorwaarden:** 004.
**Machine:** `media01`, IP `10.20.27.172`.

- [x] 022.1 Jellyfin-container via Compose, CPU/RAM-limieten, media **read-only** gemount. (afgerond 2026-12-10, bewijs: runbook sectie 24, beslissing #40)
- [x] 022.2 (gedaan 2026-12-10, bewijs: runbook sectie 25, beslissing #41) Eén library met één of twee korte testbestanden, max. 1 GB totaal (bv. het Internet
      Archive-voorbeeld uit de opdracht), legaal en controleerbaar verkregen.
- [x] 022.3 (gedaan 2026-12-10, bewijs: runbook sectie 24 en 25) Geen brede publicatie van poort 8096 (voorbereidend op backendisolatie, techniek uit stap 014).
- [x] 022.4 (gedaan 2026-12-10, bewijs: runbook sectie 25) Browsergebaseerde direct-playtest (geen transcoding/hardware acceleration nodig).

**Klaar als:** Jellyfin draait, speelt het testbestand af via direct play, en 8096 is nog niet breed
gepubliceerd.
**Resultaat (afgerond 2026-12-10):** Jellyfin 10.10.7 draait, de library pp-testmedia toont de testvideo (66 MiB), direct play is bewezen en poort 8096 staat enkel op het labadres. De Traefik-route en de backendisolatie van 8096 volgen in 023 (zie STATUS.md). Bewijs: runbook sectie 24 en 25, decisions-log #40 en #41.
**Bewijs/test-ID's:** voorbereidend op JEL-01, PRX-02.
**Bestanden om bij te werken:** `media01/compose.yml`.

---

## 023 — Jellyfin OIDC-koppeling met Authentik

**Versiekeuze (2026-12-10): de student liet de AI kiezen, plugin 3.5.2.4 op Jellyfin 10.10.7 (decisions-log #43, aanname, de docent moet nog bevestigen). Oorspronkelijk: welke versie van de Jellyfin SSO/OIDC-plugin goedgekeurd is, moet de docent nog
bevestigen (open vraag 4 in STATUS.md).** Zodra bekend, deze stap volledig uitwerken.

**Doel:** Jellyfin koppelen aan Authentik via OIDC (eis 6.8).
**Voorwaarden:** 019, 020, 022, **en een bevestigde plugin-versie**.
**Machine:** `media01`, IP `10.20.27.172`.

- [x] 023.1 (gedaan 2026-12-10, bewijs: runbook sectie 27, decisions-log #43) Goedgekeurde OIDC-plugin installeren, strikte redirect URI, relevante scopes/claims zonder
      volledige tokens te publiceren. Gedaan: plugin 3.5.2.4, strikte redirect-URI, standaardscopes. Niet gedaan: de groepsclaim en de scopes in de provider zijn niet apart gecontroleerd, dat hoort bij 023.2.
- [x] 023.2 (gedaan 2026-12-10, bewijs: runbook sectie 28, decisions-log #44; de weigering komt van de Authentik-binding, de rolcontrole in de plugin is niet apart getest) Alleen `pp-media-users` krijgt toegang; test met een toegelaten media-user (JEL-01) en een
      geweigerde playtester (JEL-02).
- [x] 023.3 (gedaan 2026-12-10, bewijs: runbook sectie 29; de weigering heeft geen eigen event en is enkel indirect terug te vinden) Login/deny/beheerwijzigingen terugvindbaar in de audit events.
- [x] 023.4 (gedaan 2026-12-10, het bestaande pp-jf-admin is het break-glassaccount en er is geen nieuw account aangemaakt; bewijs: runbook sectie 30, beslissing #45, docs/access/break-glass.md; de test bij Authentik-uitval volgt in 026 en na 023.6 moet de login opnieuw getest worden) Lokaal, gecontroleerd break-glassaccount aanmaken, veilig documenteren **zonder het wachtwoord**.
- [x] 023.5 (gedaan 2026-12-10, bewijs: runbook sectie 31 en docs/access/enrollment-lifecycle.md; het intrekken van de Jellyfin-aanmelding via het Dashboard is niet getest, de student gaat ervan uit dat het werkt) Deactivatie van een testaccount onderzoeken met een nieuwe én een bestaande sessie.
- [x] 023.6 (gedaan 2026-12-11, bewijs: runbook sectie 32; het Tailscale-pad en het bronadres via Traefik zijn niet onderzocht) Backendisolatie afronden (poort 8096 enkel bereikbaar vanaf edge01, techniek uit stap 014) —
      test PRX-02.

**Klaar als:** alle subtaken getest en gedocumenteerd zijn.
**Resultaat (afgerond 2026-12-11):** JEL-01 en JEL-02 zijn bewezen in 023.2, PRX-02 in 023.6 (pc timeout exitcode 28, edge01 en Traefik 302, ook na een herstart van media01). Break-glasslogin en SSO-login zijn na de afscherming opnieuw getest via `jellyfin.pixelpeak.test`. Beperkingen: het bronadres via Traefik is edge01, het Tailscale-pad naar 8096 is niet apart getest en de docent moet de pluginversie nog bevestigen. Bewijs: runbook sectie 32.
**Bewijs/test-ID's:** JEL-01, JEL-02, PRX-02.
**Bestanden om bij te werken:** `media01/compose.yml`, `docs/access/identity-access-matrix.md`.

---

## 024 — Adminapp + forward auth + TOTP

**Doel:** de meegeleverde `app.py` (adminapp) draaiend krijgen achter Traefik forward auth, gebonden aan
`pp-it-admins`, met TOTP als step-up MFA (eis 6.9).
**Voorwaarden:** 012, 019, 020.
**Machine:** `media01` (container) + `edge01` (Traefik-route/forward auth).

- [x] 024.1 (gedaan 2026-12-10, bewijs: runbook sectie 26, decisions-log #42) `app.py` als container op media01, poort niet breed gepubliceerd (zelfde isolatietechniek als
      stap 014).
- [x] 024.2 (gedaan 2026-12-11, bewijs: runbook sectie 33, decisions-log #46) Traefik-route `admin.pixelpeak.test` met Authentik forward auth (outpost), gebonden aan
      `pp-it-admins`.
- [x] 024.3 (gedaan 2026-12-20, bewijs: runbook sectie 34, decisions-log #47) TOTP als step-up MFA inschakelen en testen.
- [x] 024.4 (gedaan 2026-12-22, bewijs: runbook sectie 35) Header-spoofingtest: een zelf aangeleverde `X-Authentik-*`-header mag de login niet omzeilen
      (adminapp vertrouwt identity-headers enkel van Traefik).
- [x] 024.5 (gedaan 2026-12-22, bewijs: runbook sectie 36) Fail-closed testen: bij uitval van Authentik/outpost sluit de route (geen toegang in plaats van
      open).

**Klaar als:** alle vijf subtaken getest en gedocumenteerd zijn.
**Resultaat (afgerond 2026-12-22):** IAM-01 en IAM-02 bewezen en fail-closed getest voor de adminapp. Beperking: het Tailscale-pad naar admin.pixelpeak.test is niet getest. Bewijs: runbook sectie 33 tot en met 36.
**Bewijs/test-ID's:** IAM-01, IAM-02 (en bijdrage aan FAIL-01, zie stap 026).
**Bestanden om bij te werken:** `media01/adminapp/`, `media01/compose.yml`, `edge01/traefik/dynamic.yml`.

---

## 025 — Wereldkaart + forward auth + groep

**Doel:** de wereldkaart (stap 017) koppelen aan Authentik forward auth, enkel toegankelijk voor
`pp-map-viewers` (eis 6.10, test MAP-01/MAP-02).
**Voorwaarden:** 017, 018, 019, 020.
**Machine:** `game01` (backend) + `edge01` (Traefik/forward auth).

- [x] 025.1 Traefik forward auth toevoegen aan de `map.pixelpeak.test`-route, gebonden aan `pp-map-viewers`
      (en eventueel `pp-it-admins`, indien gemotiveerd).
- [x] 025.2 Testen: een `pp-map-viewers`-lid ziet de kaart (MAP-01); een aangemelde gebruiker met enkel
      `pp-playtesters`/`pp-media-users`/`pp-pending-players` wordt geweigerd (MAP-02).
- [x] 025.3 Header-spoofingtest voor de kaartbackend (zelfde opzet als 024.4) — bevestigt MAP-03 volledig.
- [x] 025.4 Fail-closed testen bij uitval van Authentik/outpost.

**Klaar als:** alle vier subtaken getest en gedocumenteerd zijn.
**Bewijs/test-ID's:** MAP-01, MAP-02, MAP-03 (volledig).
**Bestanden om bij te werken:** `edge01/traefik/dynamic.yml`, `docs/access/identity-access-matrix.md`.

---

## 026 — Fail-closed gedrag testen (FAIL-01)

**Doel:** bevestigen dat Jellyfin-login, adminapp en wereldkaart veilig (dicht) reageren bij uitval van
Authentik/de outpost, en dat de publieke uitnodigingspagina **wel** bereikbaar blijft (die heeft geen
Authentik-afhankelijkheid).
**Voorwaarden:** 023, 024, 025.
**Machine:** `media01` (Authentik stoppen) + testen vanaf `edge01`/pc.

- [x] 026.1 (gedaan 2026-12-22, bewijs: runbook sectie 41) Authentik (of de outpost) tijdelijk stoppen, en voor elk van de drie beschermde diensten
      bevestigen dat nieuwe logins/toegang geweigerd worden (niet per ongeluk toegelaten).
- [x] 026.2 (gedaan 2026-12-22, bewijs: runbook sectie 41) Bevestigen dat `join.pixelpeak.test` gewoon bereikbaar blijft tijdens die uitval.
- [x] 026.3 (gedaan 2026-12-22, bewijs: runbook sectie 41) Authentik herstarten en bevestigen dat alles weer normaal werkt.

**Klaar als:** alle drie subtaken getest en gedocumenteerd zijn.
**Bewijs/test-ID's:** FAIL-01.
**Bestanden om bij te werken:** `docs/testing/acceptance-tests.md`.

---

## 027 — Volledige testmatrix invullen (28 tests)

**Doel:** `docs/testing/acceptance-tests.md` aanmaken met alle 28 verplichte tests, elk met datum,
uitvoerder, precondities + identiteit, actie, verwacht resultaat, werkelijk resultaat, status
(PASS/FAIL/BLOCKED), beknopt bewijs, issueverwijzing bij afwijking.
**Voorwaarden:** alle voorgaande teststappen (vooral 014 t.e.m. 026) moeten hun bewijs al verzameld hebben.
**Machine:** geen (documentatiewerk), bewijs komt van eerdere stappen.

- [x] 027.1 Alle 28 test-ID's (zie lijst hieronder) overnemen met het bewijs dat in eerdere stappen is
      verzameld.
- [x] 027.2 Voor elke test die nog FAIL/BLOCKED is: een issue/notitie maken en terugkoppelen naar de
      bijbehorende stap hierboven.

**Volledige lijst van de 28 test-ID's** (voor controle, zodat er geen vergeten wordt): PVE-01, SEC-01,
SEC-02, MGT-01, VPN-01, VPN-02, VPN-03, VPN-04, DNS-01, PRX-01, PRX-02, PRX-03, WEB-01, WEB-02, JEL-01,
JEL-02, IAM-01, IAM-02, IAM-03, IAM-04, IAM-05, IAM-06, MAP-01, MAP-02, MAP-03, FAIL-01, MC-01, MC-02.

**Klaar als:** alle 28 tests een status hebben (PASS, of FAIL/BLOCKED met een verwijzing naar een open
issue) en negatieve tests even zorgvuldig gedocumenteerd zijn als positieve.
**Bewijs/test-ID's:** alle 28.
**Bestanden om bij te werken:** `docs/testing/acceptance-tests.md` (nieuw).

---

## 028 — Incidentrapport

**Doel:** één incident over meerdere lagen onderzoeken en documenteren (eis 6.12, 9 onderdelen).
**Voorwaarden:** geen harde afhankelijkheid, maar best na 014 (zie hieronder).
**Machine:** n.v.t. (documentatie), gebaseerd op een echt voorgevallen probleem.

- [x] 028.1 (gedaan 2026-12-22: stap 014 gekozen) **Sterke kandidaat:** het backendisolatie-probleem uit stap 014 (poort 8081 blokkeerde ook
      toegelaten verkeer) is een echt, meerlaags probleem (Docker DNAT vs iptables-keten vs conntrack) en
      leent zich uitstekend als incidentrapport, mits het uiteindelijk is opgelost en de echte oorzaak
      bekend is. Gebruik dat als basis, tenzij zich onderweg een ander, leerrijker incident voordoet.
- [x] 028.2 (gedaan 2026-12-22: docs/operations/incident-report.md) Rapport opstellen met de negen verplichte onderdelen: symptoom/impact, verwachte werking,
      hypothesen in logische volgorde, gebruikte commando's/logs/events, root cause, oplossing, postchecks,
      preventieve maatregel, preventieve opvolging.

**Klaar als:** het rapport alle negen onderdelen bevat en aantoonbaar op een echt voorgevallen, opgelost
probleem is gebaseerd (geen secrets/gevoelige logs).
**Bewijs/test-ID's:** n.v.t. (apart leverstuk).
**Bestanden om bij te werken:** `docs/operations/incident-report.md` (nieuw).

---

## 029 — Risicoregister

**Doel:** resterende risico's benoemen (vereist voor zowel de repo als de verdediging).
**Voorwaarden:** goed zicht op de hele opzet, dus laat dit vrij laat in het project.
**Machine:** n.v.t.

- [x] 029.1 Risico's inventariseren (bv. solo-uitvoering/tijdsdruk, single point of failure Authentik,
      geen TLS tenzij bonus opgepakt, beperkte testdekking van sommige padanalyses, enz.).
- [x] 029.2 Per risico: impact, kans, eventuele mitigatie of bewuste aanvaarding.

**Klaar als:** het document een redelijke, eerlijke set risico's bevat, niet enkel triviale.
**Bestanden om bij te werken:** `docs/testing/risk-register.md` (nieuw).

---

## 030 — Architectuurschema

**Doel:** een overkoepelend architectuurschema en -overzicht (eis 9, repository-vereiste).
**Voorwaarden:** de meeste componenten moeten al bestaan om een kloppend schema te tekenen — dus laat dit
laat in het project, ná minstens 023/024/025.
**Machine:** n.v.t.

- [x] 030.1 Diagram (tekst/ASCII of afbeelding) met alle VM's, netwerken, Tailscale-paden, Traefik-routes en
      de vijf toegangspatronen uit de opdracht (secties 3.1 t.e.m. 3.5).
- [x] 030.2 `docs/architecture/overview.md` schrijven die het diagram toelicht voor een nieuwe lezer.

**Klaar als:** een buitenstaander aan de hand van dit document en diagram de volledige verkeersketen van elk
van de vijf toegangspatronen kan volgen.
**Bestanden om bij te werken:** `docs/architecture/overview.md` (nieuw).

---

## 031 — Procesdossier afwerken

**Doel:** het procesdossier (eis 9.1) samenstellen: chronologische bouwvolgorde, belangrijkste keuzes,
verwijzingen naar commits/issues/test-ID's, gebruikte bronnen, problemen/mislukte pogingen/bijsturingen,
controles per laag, korte reflectie.
**Voorwaarden:** vrijwel alle voorgaande stappen, want dit vat ze samen.
**Machine:** n.v.t.

- [x] 031.1 Bouwvolgorde per laag samenvatten (VM's → netwerk → VPN → reverse proxy → identity →
      applicaties → tests), met verwijzing naar de relevante stappen/commits hierboven.
- [x] 031.2 Problemen en bijsturingen die technisch relevant waren expliciet benoemen — het
      backendisolatie-probleem (stap 014) hoort hier zeker bij, ook los van het incidentrapport (028), want
      dit mag breder zijn dan dat ene rapport.
- [x] 031.3 Korte, eerlijke reflectie: wat zou achteraf anders/beter aangepakt worden.

**Klaar als:** het dossier een samenhangend, controleerbaar verhaal vertelt dat niet louter een kopie is van
de decisions-log of losse docs, maar ze samenbrengt.
**Bestanden om bij te werken:** `docs/architecture/overview.md` (procesdossier-sectie) of een apart bestand
als dat overzichtelijker is — beslis dit bij aanvang van deze stap en documenteer de keuze.

---

## 034 — (Bonus) Uitbreidingen sectie 13

**Toch uitgevoerd op keuze van de student (decisions-log #54).**

**Volgorde:** op vraag van de student (2026-12-28) komt deze stap vóór 032 en 033. De opdracht (sectie 13)
zegt: werk pas aan uitbreidingen wanneer alle minimumtests slagen. SEC-01 stond bij stap 027 op BLOCKED
(issue T-01): controleer dat eerst.

**Keuze van de student:** alles wat relatief snel via PowerShell-commando's op te zetten is. Wat te veel tijd
kost via een GUI, valt weg. Bonus is maximaal 5 punten; een uitbreiding telt alleen als ze gedocumenteerd,
beveiligd en getest is.

Van makkelijk naar moeilijk:
- [x] 034.4 (gedaan 2026-12-28, bewijs: docs/testing/ci-checks.md) Geautomatiseerde configuratie-/securitychecks in CI.
- [x] 034.5 (gedaan 2026-12-28, bewijs: docs/testing/ci-checks.md) Extra, geautomatiseerde policytests die verboden toegang aantoonbaar verboden houden.
- [x] 034.3 (gedaan 2026-12-28, bewijs: monitoring/README.md) Waarschuwingen bij hoog CPU-/RAM-/diskgebruik (script met drempels, zonder monitoringplatform).
- [x] 034.6 (gedaan 2026-12-28, bewijs: monitoring/README.md) Een eenvoudige statuspagina met veilige healthinformatie (configuratie in bestanden, geen GUI).

Niet gekozen (inschatting: te veel werk of GUI-stappen):
- 034.1 TLS op alle hostnamen.
- 034.2 Centrale monitoring.

**Klaar als:** de vier gekozen uitbreidingen gedocumenteerd, beveiligd en getest zijn.
**Bestanden om bij te werken:** afhankelijk van de uitbreiding, te bepalen bij aanvang.

---

## 032 — Bijdrage- en reflectienota

**Doel:** eis uit sectie 4/9: een bijdrageoverzicht. Voor een solo-project is dit kort maar nog steeds
verplicht (en relevant voor de individuele verdediging, sectie 12.2 punt "eigen bijdrage").
**Voorwaarden:** geen.
**Machine:** n.v.t.

- [x] 032.1 (gedaan 2026-12-28: docs/architecture/bijdrage-reflectie.md) Kort overzicht: alle onderdelen zijn door de student zelf gebouwd (solo), met een eerlijke
      inschatting van bestede uren t.o.v. de richtwaarde van 25-30 uur.
- [x] 032.2 (gedaan 2026-12-28: docs/architecture/bijdrage-reflectie.md) Reflectie op wat goed ging en wat lastig was, specifiek voor de individuele verdediging
      (architectuur uitleggen, testresultaten interpreteren, troubleshooten, eigen bijdrage).

**Klaar als:** het document klaar is en eerlijk is (geen overdrijving, geen onderschatting).
**Bestanden om bij te werken:** `docs/architecture/overview.md` of een apart bestand (zelfde opmerking als
stap 031).

---

## 033 — Eindcheck en voorbereiding mondelinge verdediging

**Doel:** de volledige eindcheck (sectie 15 van de opdracht) nalopen, en de verdediging voorbereiden
(sectie 11: ±4 min architectuur, ±8 min live demo, ±5 min aangewezen negatieve test, rest individuele
vragen).
**Voorwaarden:** letterlijk alle voorgaande stappen (dit is de allerlaatste controle vóór
indiening).
**Machine:** n.v.t. voor de check zelf; demo-oefening op alle drie de VM's.

- [ ] 033.1 Eindchecklist uit de opdracht (sectie 15) item voor item aflopen en bevestigen.
- [x] 033.2 Slotvraag van de opdracht beantwoorden en in het dossier opnemen: *"Waarom hebben de publieke
      uitnodigingspagina, Jellyfin, de groepsgebonden wereldkaart en Minecraft verschillende
      beveiligingslagen nodig, en hoe voorkomen jullie dat registratie, VPN-toegang, een reverse proxy of
      een geslaagde login onbedoeld te veel vertrouwen geeft?"*
- [x] 033.3 (2026-12-28: enrollment geoefend en voorcontrole OK; Jellyfin, kaart en Minecraft niet opnieuw geoefend, keuze student) Live demo-oefening: uitnodiging/enrollment, Jellyfin, wereldkaart, Minecraft — elk binnen de
      tijdslimieten uit sectie 11.
- [x] 033.4 Minstens één negatieve test/foutscenario goed kunnen tonen en uitleggen (de docent kiest er
      tijdens de verdediging zelf één).
- [x] 033.5 Resterende risico's (uit stap 029) kunnen benoemen, en minstens één component buiten de eigen
      hoofdtaak kunnen toelichten (relevant, ook al is dit een solo-project — sectie 12.2 vraagt dit
      expliciet).

**Klaar als:** alle vijf subtaken afgerond zijn en de student zich klaar voelt voor de verdediging.
**Bestanden om bij te werken:** geen nieuwe, enkel laatste controle van alles.
