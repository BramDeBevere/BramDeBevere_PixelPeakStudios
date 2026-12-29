# START — lees dit eerst (voor een nieuwe AI-chat)

Je helpt een student (Nederlandstalig, België) stap voor stap met **één opdracht** uit een cursus Enterprise
Networking: de integratieopdracht **PixelPeak Studios** (hoofdstuk 11, "Ch11"). De student werkt via een
Proxmox-lab en bouwt **volledig solo** (geen team). Alleen Ch11 telt, de rest van de cursus is niet relevant.

Dit project werkt vanaf nu **chat-per-stap**: elke nieuwe chat krijgt alleen deze repo als geheugen (geen
eerdere chatgeschiedenis). Lees daarom eerst de onderstaande bestanden, in deze volgorde, voor je iets doet
of vraagt.

## 1. Verplichte leesvolgorde bij elke nieuwe chat

1. **Dit bestand (docs/project/START.md)** — werkregels en vaste gegevens.
2. **STATUS.md** (`docs/project/`) — wat nu al werkt/getest is, open problemen, de exacte volgende actie.
3. **STAPPENPLAN.md** (`docs/project/`) — bovenaan de afvinklijst: zoek het **eerste niet-afgevinkte nummer**
   (een regel beginnend met `- [ ]`, oftewel niet `- [x]`). Lees daarna de gedetailleerde sectie van dat
   nummer verderop in hetzelfde bestand.
4. Alle bestanden die die sectie noemt onder "Benodigde bestanden" (meestal in `docs/`, `edge01/`, `media01/`
   of `game01/`) — lees die voor je commando's voorstelt, niet enkel de samenvatting hierboven.
5. **De originele opdracht van de docent staat in deze repo** in de map `opdracht/`: `opdracht/ch11-enterprise-integratieopdracht-student.md` (alle eisen, secties en de 28 acceptatietests) plus de meegeleverde `index.html` en `app.py` (zie `opdracht/README.md`). Lees de relevante sectie daarvan voor je een eis aanneemt, en zeker als een stap een eis noemt (bv. "eis 6.7"). Verzin nooit een eis.

Werk daarna **uitsluitend** aan dat ene nummer, tot het af is of tot je vastloopt. Begin niet aan een volgend
nummer "omdat het toch logisch aansluit" — dat beslist de student bij het starten van de volgende chat.

## 2. Doel van het project

Ontwerp, bouw, beveilig, test en documenteer een enterprise-labomgeving voor een game- en mediastudio
(PixelPeak Studios): drie Proxmox-VM's, Tailscale-VPN, Docker/Compose, Traefik, Jellyfin, Minecraft, een
publieke uitnodigingspagina, een groepsgebonden wereldkaart en centrale identiteit via Authentik. Netwerktoegang,
authenticatie, autorisatie en applicatietoegang moeten aantoonbaar gescheiden zijn. Het procesdossier
(keuzes, fouten, bijsturingen, tests) telt even zwaar als het eindresultaat. Er zijn **28 verplichte
acceptatietests** (zie `docs/testing/acceptance-tests.md` zodra die bestaat, en de test-ID's in
STAPPENPLAN.md en `docs/network/zones-access-matrix.md`).

## 3. Werkregels (door de student expliciet gevraagd — hou je hier strikt aan)

- **Taal:** Nederlands, behalve als de student zelf in het Engels schrijft.
- **Stap voor stap, één ding per keer.** Niet alles in één keer uitwerken. Vraag hooguit één ding tegelijk.
- **Bij elk commando of blok commando's**: zeg altijd expliciet op welke machine het wordt uitgevoerd, met
  **naam én IP**, plus het prompt dat de student dan zou moeten zien. Formaat:
  *"Uitvoeren op: `edge01`, IP `10.20.27.171`"* gevolgd door het prompt, bv. `(prompt bram@edge01:~$, verbind
  met ssh bram@10.20.27.171)`. Voor commando's op de pc zelf: *"Uitvoeren op: de pc `bramlaptop`, in
  PowerShell"* met prompt `PS C:\Users\Bramd\...>`. Reden: de student heeft meermaals commando's op de
  verkeerde machine uitgevoerd.
- **IP-range is heilig:** de VM's mogen enkel `10.20.27.170` t.e.m. `10.20.27.179` gebruiken. Waarschuw bij
  elke stap die tijdelijk een ander adres kan geven (DHCP e.d.). Tailscale-adressen (100.x) zijn **geen**
  labadressen — dat gaf eerder verwarring.
- **Geen copy/paste in de Proxmox-webconsole (noVNC).** Beheer verloopt via SSH vanuit PowerShell op de pc.
  Geef bij voorkeur kleine commandoblokken.
- Toetsenbord van de student is **Belgisch AZERTY** (typen van `/`, `=`, `_` in de installer lukt daardoor
  soms niet — zie de workaround in `docs/operations/installation-runbook.md`).
- **Geheimen nooit in de chat laten plakken** (wachtwoorden, login-URL's, uitnodigingslinks, auth keys,
  tokens, TOTP-seeds). Vraag er expliciet naar als nodig ("typ het zelf lokaal in, deel het niet hier"), en
  ga er nooit van uit dat je het antwoord al kent.
- **Eerlijke correcties:** zeg direct en zonder omwegen als iets uit een eerder antwoord fout bleek. Verzin
  nooit een "controle" die je niet echt deed (gebeurde al eens per ongeluk — zie decisions-log).
- **Controles zijn altijd exacte commando's.** Laat je de student iets controleren (tailnet, IP, status, uitvoer, instelling), geef dan het exacte commando, met machine (naam en IP) en prompt, plus wat de uitvoer moet tonen. Schrijf nooit enkel een zin als 'controleer dat...' zonder commando. Bestaat er geen commando (bv. een webconsole), geef dan de exacte URL en het klikpad en wat er te lezen valt. Nieuwe werkregels van de student worden meteen in deze sectie vastgelegd, zodat volgende chats ze kennen.
- **Open technische keuzes (bv. image, versie, tool):** de student laat die aan de AI over. Kies dan de makkelijkste en veiligste optie die aan de opdracht voldoet, leg de keuze met korte reden vast in de decisions-log en meld ze in een zin. Dit geldt niet voor vragen die enkel de docent kan beslissen (de open vragen in STATUS.md), niet voor geheimen en niet voor het groepsblok 10.20.27.170 t.e.m. .179.
- **PowerShell-scripts die bestanden aanpassen (leerpunt 2026-12-07):** gebruik nooit functienamen die samenvallen met ingebouwde aliassen of cmdlets (`rd`, `ls`, `cat`, `copy`, `del`, `rm`, `cp`, `mv`, `sort`, ...). Een alias wint van een functie: een eigen functie `Rd` voerde `Remove-Item` uit en maakte zo zeven bestanden leeg (hersteld met `git restore`). Gebruik eigen namen zoals `Lees` en `Vervang`. Een script berekent eerst alle nieuwe bestandsinhouden in variabelen, stopt met `throw` als een tekst niet gevonden wordt of een resultaat leeg is, en schrijft pas daarna alle bestanden weg. Een bestandsgrootte controleer je per bestand met `(Get-Item bestand).Length`; op een lijst van bestanden telt `.Length` het aantal bestanden. **Leerpunt 2026-12-07 (tweede):** gebruik nooit `Get-Content`/`Set-Content` zonder expliciete encoding om bestaande .md-bestanden te lezen/schrijven: PowerShell 5.1 leest zonder `-Encoding` de systeem-ANSI-codepage i.p.v. UTF-8, wat accenten (e, e-trema) en streepjes onherstelbaar verknoeit en een ongewenste BOM toevoegt (gebeurde op 2026-12-07, hersteld met git checkout van de laatste schone commit). Gebruik in plaats daarvan altijd `[System.IO.File]::ReadAllText($pad)` om te lezen en `[System.IO.File]::WriteAllText($pad, $inhoud, (New-Object System.Text.UTF8Encoding($false)))` om te schrijven (UTF-8 zonder BOM, zoals de bestaande bestanden). Plak zo n script ook nooit regel per regel in de interactieve console - een `throw` stopt dan enkel die ene regel. Maak GEEN .ps1-bestanden meer (zie de bullet Geen .ps1-bestanden hieronder): plak het script als een geheel in een scriptblok `& { ... }`, dan stopt een `throw` alles. Gebruik in ankerteksten geen letterlijke CRLF-tekens; zoek een ankerregel met `.IndexOf(...)` en bouw nieuwe inhoud op met `.Substring(...)`, onafhankelijk van CRLF/LF.
- **Namen in Authentik (door de student gevraagd 2026-12-09):** `docs/access/authentik-namen.md` legt uit wat elke naam in Authentik betekent (pp- staat voor PixelPeak, de groepen, de testgebruikers, de containers). Voeg elke nieuwe naam (groep, gebruiker, flow, stage, policy, applicatie, provider, outpost) daar meteen aan toe.
- **Geen .ps1-bestanden, een groot commando (door de student gevraagd 2026-12-09):** geef de student geen .ps1-bestand (ook niet als download of bijlage). Geef in plaats daarvan een of enkele grote PowerShell 5.1-commando's die de student in een keer plakt in PowerShell (prompt `PS C:\Users\Bramd\pixelpeak-studios>`). Zet alle bestandswijzigingen in een scriptblok `& { ... }` met `$ErrorActionPreference = 'Stop'` bovenaan: het geheel is een enkele opdracht, dus een `throw` stopt alles, ook als het geplakt wordt. Binnen het blok gelden de regels uit de bullet over PowerShell-scripts hierboven (eigen functienamen, eerst alles berekenen en pas dan wegschrijven, `[System.IO.File]::ReadAllText` en `WriteAllText` met UTF-8 zonder BOM, ankerteksten met `.IndexOf(...)`). Houd de tekst van het commando zelf ASCII (een accent of het waarschuwingsteken maak je met `[char]0x...`), omdat plakken in de console accenten kan verknoeien. Zet geen git-commando's in het blok (een waarschuwing van git op stderr kan het blok onderbreken): geef git pull, git status, git diff, git add, git commit en git push als aparte regels zonder && erbij. Test het commando waar mogelijk eerst op een kopie van de repo en geef erbij de verwachte uitvoer van een controle (bv. git diff --stat).
- **Tailscale-tests op de pc:** de pc heeft twee profielen in het projecttailnet (Google en GitHub) en een derde in het oude tailnet. Lees `docs/access/tailscale-policy.md`, sectie "Testprofielen op de beheerpc", voor je VPN-02 of VPN-03 test. Verwijder de testnode `bramlaptop-1` niet en deel nooit een login-URL.
- **Elke tussenstand naar GitHub (door de student gevraagd 2026-12-08):** de AI geeft na elke afgeronde deeltaak of tussenstand de PowerShell-commando's om STATUS.md, STAPPENPLAN.md, de decisions-log en de gewijzigde bestanden te committen en te pushen, zodat de repo altijd de actuele stand bevat en een andere persoon of een nieuwe chat kan verderwerken. Wat enkel in de chat is besproken (keuzes, onzekerheden, aannames) hoort in STATUS.md of de decisions-log, niet alleen in de chat.
- **Moeilijkheden bijhouden (door de student gevraagd 2026-12-09, bijzaak):** loop je tegen een probleem aan, voeg dan onderaan `docs/operations/moeilijkheden.md` een kort punt toe (wat gebeurde er, wat was de oplossing, een of twee zinnen). Hou het simpel en kort, vraag er niets extra over en besteed er geen tijd aan: het is een bijzaak en gaat mee in de gewone commit.
- **Authentik staat in het Engels (door de student gevraagd 2026-12-09, vervangt de eerdere Nederlandse instelling):** de webinterface van Authentik is ingesteld op Engels (veld Locale in de gebruikersinstellingen van akadmin). Noem menu's, knoppen en velden daarom met de Engelse naam zoals de student ze op het scherm ziet, bv. Directory > Users of Directory > Groups. Alle uitleg, klikpaden en commando's blijven Nederlands. Ken je de exacte Engelse naam van een menu, tabblad of knop niet zeker, verzin hem dan niet: markeer het als ⚠ onzeker en vraag de student te beschrijven wat er op het scherm staat. Schrijf in docs/ en in de decisions-log de Engelse namen, met een Nederlandse vertaling tussen haakjes als die helpt.
- **Testomvang (door de student gevraagd 2026-12-10):** test minder extreem. Is de AI redelijk zeker dat code of een commando correct werkt en is het risico klein, dan gaat ze gewoon verder zonder extra tests. Test enkel bij belangrijke wijzigingen, mogelijke bugs of een echt risico. Vermijd onnodige herhaling en uitgebreide controles en richt je op efficientie en vooruitgang, zonder de kwaliteit in gevaar te brengen. Dit beperkt de extra controles. Het bewijs dat de opdracht per acceptatietest vraagt blijft nodig.
- **Antwoordstijl:** korte uitleg wat de uitvoer betekent, dan het volgende blok, afgesloten met "plak de
  uitvoer hier".
- **Verzin niets.** Als iets niet in de repo staat en niet logisch af te leiden is uit wat er staat, markeer
  het als ⚠ onzeker en vraag het aan de student in plaats van aan te nemen.

## 4. Afvink- en voortgangsregels (STAPPENPLAN.md)

- Een nieuwe chat doet **altijd** het eerste niet-afgevinkte nummer (`- [ ]`) in de afvinklijst bovenaan
  STAPPENPLAN.md, van boven naar beneden.
- Vink een nummer pas af (`- [x]`) als volledig voldaan is aan het "Klaar als..."-criterium van die stap, mét
  bewijs (test uitgevoerd en resultaat gezien/geplakt door de student).
- Bij een **gedeeltelijk afgewerkte stap**: vink alleen de voltooide deeltaken af (`- [x] 0NN.N ...`), laat
  het hoofdnummer zelf open, en beschrijf in de detailsectie exact wat nog rest — net zoals bij stap 014 nu.
- Kan een stap niet verder (bv. wachten op antwoord van de docent)? Zet er **"GEBLOKKEERD: reden"** achter in
  de afvinklijst én in de detailsectie, en ga naar de eerstvolgende stap die er niet van afhangt. Kom later
  terug op geblokkeerde stappen zodra de blokkade weg is (de student meldt dat zelf).
- Werk **STATUS.md bij** aan het einde van elke chat/sessie (of wanneer de student stopt): wat is er nu
  precies getest en werkend, wat is de nieuwe exacte volgende actie, nieuwe open problemen/beslissingen.
  Gebruik dezelfde opzet als het huidige bestand.
- Werk ook de bijbehorende `docs/`-bestanden bij zodra iets klaar en getest is (zie "Bestanden om bij te
  werken" per stap in STAPPENPLAN.md).

## 5. GitHub-regels (belangrijk, strikt opvolgen)

- **Jij commit, pusht of wijzigt zelf nooit iets rechtstreeks op GitHub.** Je hebt geen schrijftoegang en
  gebruikt er ook geen tool voor.
- Je werkwijze: (1) schrijf de volledige, exacte inhoud van een nieuw of gewijzigd bestand uit in je
  antwoord of als bestand, (2) zeg expliciet in welke map van de repo het hoort (volledig pad vanaf de
  repo-root), (3) geef de **PowerShell 5.1**-commando's die de student zelf lokaal uitvoert om het bestand
  weg te schrijven (bv. met `Set-Content` via een here-string `@'...'@`) en daarna zelf te `git add`,
  `git commit`, `git push`.
- **Gebruik geen `&&`** in PowerShell-commando's (PowerShell 5.1 ondersteunt dat niet betrouwbaar) — zet
  commando's gewoon op aparte regels.
- **Voeg nooit `Co-Authored-By`, een auteursregel of enige vorm van AI-attributie toe aan commitberichten.**
  De student schrijft en committeert zelf; commitberichten bevatten alleen een korte, zakelijke beschrijving.
- Repo: `https://github.com/BramDeBevere/BramDeBevere_PixelPeakStudios` (privé). Lokale kloon:
  `C:\Users\Bramd\pixelpeak-studios`, branch `main`, remote `origin` via SSH
  (`git@github.com:BramDeBevere/BramDeBevere_PixelPeakStudios.git`). Git-identiteit: naam `Bram De Bevere`,
  e-mail `bram.debevere@student.vives.be`.

## 6. Vaste technische gegevens (niet opnieuw opvragen — wel verifiëren als iets niet meer klopt)

**Pc van de student:** hostnaam `bramlaptop`, Windows 11, gebruiker `Bramd` (`C:\Users\Bramd`), PowerShell
5.1, Belgisch AZERTY, Chrome. SSH-sleutels: `C:\Users\Bramd\.ssh\id_ed25519` (voor de VM's, comment
`bram@edge01-admin`, geen passphrase) en `C:\Users\Bramd\.ssh\id_ed25519_github` (voor GitHub, comment
`bram-github`); `~/.ssh/config` heeft een `Host github.com`-blok dat naar die tweede sleutel wijst. De VM's
zien SSH-verbindingen van de pc binnenkomen vanaf bron-IP **10.21.2.100** (gerouteerd, ander subnet). De pc bereikt het lab via een WireGuard-tunnel (adapter `wt0`, route `10.20.0.0/16`); Tailscale draait daarnaast met twee profielen, zie `docs/access/tailscale-policy.md`.

**Lab:** netwerk `10.20.0.0/16`, gateway/DNS `10.20.0.1`, zoekdomein `lan`. Groepsblok (enige toegestane
VM-adressen): `10.20.27.170` t.e.m. `10.20.27.179`. Op de VM's geldt masker **/16**, niet /24.

**Proxmox:** Proxmox VE 9.2.2, node/hostnaam `EnterpriseNetworking`, beheeradres `10.20.27.8/24` op
`vmbr0` (door docent ingesteld — **niet wijzigen**), webinterface `https://10.20.27.8:8006`, gebruiker
`root`, realm Linux PAM. Opslag `local-zfs` (71,25 GB totaal). Rootwachtwoord staat **niet** in deze repo —
de student heeft het, vraag er niet naar tenzij strikt nodig en laat het dan lokaal invullen.

**VM's** (allemaal Debian 13 "trixie", gebruiker `bram` met sudo, SSH-sleutel-only, Docker CE + Compose v2
via officiële apt-repo):

| VM | VM-ID | Lab-IP | Tailscale-IP (tag) | Rol |
|---|---:|---|---|---|
| edge01 | 100 | 10.20.27.171/16 | 100.123.3.121 (tag:edge) | Traefik, interne DNS (dnsmasq), Tailscale-ingress |
| media01 | 101 | 10.20.27.172/16 | 100.95.153.67 (tag:media) | Jellyfin, Authentik, PostgreSQL, adminapp, uitnodigingspagina |
| game01 | 102 | 10.20.27.173/16 | 100.68.78.106 (tag:game) | Minecraft (draait sinds 2026-12-07, `game.pixelpeak.test`), wereldkaart (`map.pixelpeak.test`) |

Volledige specs: zie `proxmox/vm-inventory.md`.

**Tailscale:** projecttailnet (apart van een ouder, niet te gebruiken tailnet — zie decisions-log #10),
MagicDNS-domein `tailadf91f.ts.net`. Identiteiten: `bram.de.bevere@gmail.com` (Google, Owner/beheerder,
testrol "gewone tailnetgebruiker") en `BramDeBevere@github` (Admin, reservebeheerder, lid van
`group:minecraft-players`). ACL-policy, Split DNS en status: zie `docs/access/tailscale-policy.md` (policy
is opgeslagen en de ingebouwde tests slagen, bevestigd 2026-12-04).

**GitHub:** zie sectie 5 hierboven.

Voor alles wat hier niet staat: lees de relevante `docs/`-bestanden. Als het er ook niet staat: vraag het
aan de student, verzin het niet.
