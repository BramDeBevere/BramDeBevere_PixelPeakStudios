# Beslissingenlogboek

| # | Beslissing | Reden |
|---|---|---|
| 1 | Debian 13.7.0 netinst, tekstinstaller, Ã©Ã©n partitie (geen LVM/encryptie), alleen SSH server + standard system utilities | Kleine VM's, minimale software (eis 6.1.6), geen desktop |
| 2 | Rootwachtwoord leeg laten bij nieuwe VM's | Installer blokkeert dan root-login en geeft de gebruiker automatisch sudo |
| 3 | Netwerk via /etc/network/interfaces (ifupdown), vast adres /16, DNS 10.20.0.1 | Standaard netwerkbeheer op Debian 13; /16-masker is een eis (5.2) |
| 3b | dhcpcd-base verwijderd op edge01 | Voorkomt een later DHCP-adres buiten het groepsblok op ens18 |
| 4 | Netwerkkaart tijdelijk loskoppelen tijdens installatie | AZERTY+noVNC lieten het kernelparametertrucje niet toe; zo dwingt de installer een handmatig adres af binnen het groepsblok |
| 5 | Resourcebudget exact volgens de opdracht, ballooning uit | Geen overcommit/swap; marge van ~21 GB op local-zfs (> vereiste 15 GB) |
| 6 | Docker via Docker's eigen apt-repository (vastgepinde sleutel), niet get.docker.com of docker.io | Reproduceerbaar en bijwerkbaar met apt |
| 6b | bram niet in groep docker, beheer met sudo docker | Groep docker geeft praktisch root; least privilege |
| 6c | --no-install-recommends op media01/game01, niet op edge01 | git/pigz/docker-ce-rootless-extras niet nodig op media01/game01 |
| 7 | SSH: ed25519-sleutel vanaf de pc, wachtwoord- en root-login uit, geen Tailscale SSH | SSH blijft apart beveiligd met Linux-accounts/sleutels (eis 6.1/6.4) |
| 8 | Tijdzone Europe/Brussels, systemd-timesyncd, multi-user.target op alle VM's | Consistente logtijden, geen overbodige grafische target |
| 9 | Poortinventarissen met `sudo ss -tuln` (zonder -p) | Vermijdt valse verschillen door wisselende proces-ID's (eis 6.1.8) |
| 10 | Apart projecttailnet (Google-identiteit), niet het bestaande GitHub-tailnet hergebruiken | Oud tailnet had allow-all policy en vreemde/andere machines; opdracht vraagt een gecontroleerd tailnet met deny-by-omission |
| 11 | Google-account = Owner + testrol "gewone tailnetgebruiker"; GitHub-account = reservebeheerder + Minecraft-testspeler | Solo-student heeft toch twee identiteiten nodig voor positieve/negatieve VPN-tests; eerlijk gedocumenteerd dat beide van dezelfde persoon zijn |
| 12 | Policy: tags tag:edge/media/game (owner autogroup:admin), group:minecraft-players, twee grants, geen ssh-blok, tests-blok | Eis 6.3/6.4: gewone gebruiker bereikt DNS+Traefik, alleen Minecraft-groep bereikt 25565 |
| 13 | Tailscale met --accept-dns=false, interactieve login, tags via --advertise-tags, geen auth keys/ssh/routes/exit-node | Voorkomt overschrijven van resolv.conf; auth keys zijn secrets; subnetroutes/exit nodes zijn verboden (eis 6.4) |
| 14 | Repo-structuur volgens opdracht sectie 9 | Voorgeschreven structuur |
| 15 | Proxmox-beheeradres 10.20.27.8/24 niet gewijzigd; .170 blijft gereserveerd | Door docent ingesteld (4.1); antwoord docent afwachten voor buitenste VM |
| 16 | Split DNS via twee aparte dnsmasq-instanties op edge01 (Ã©Ã©n per interface: labadres en tailscale0), i.p.v. Ã©Ã©n instantie | Lokale labclients en tailnetgebruikers moeten een ander IP terugkrijgen voor dezelfde naam (labadres resp. Tailscale-adres van edge01); dnsmasq kan dat niet met Ã©Ã©n instantie per adres combineren, vandaar bind-interfaces (lab) / bind-dynamic+interface=tailscale0 (ts) |
| 17 | Traefik: entrypoints web/websecure gebonden op 0.0.0.0, geen aparte "lokaal"- en "tailscale"-entrypoint | Zelfde host, twee interfaces; 0.0.0.0 bedient beide adressen met identieke routes. Scheiding tussen "kan verbinden" en "mag gebruiken" gebeurt door Authentik, niet door Traefik te splitsen |
| 18 | Traefik: Docker-provider uitgeschakeld, enkel file-provider gebruikt | Docker-provider gaf blijvende API-versiefout (client 1.24 vs minimum 1.40) in Traefik v3.2; niet nodig omdat alle backends (media01/game01) extern zijn, niet op dezelfde Docker-host als Traefik |
| 19 | Backendisolatie via DOCKER-USER-keten (iptables) met `-m conntrack --ctorigdstport` i.p.v. `--dport` | Docker voert DNAT uit vÃ³Ã³r de DOCKER-USER-keten; op dat moment is de zichtbare bestemmingspoort al de interne containerpoort, niet de gepubliceerde poort. `--ctorigdstport` matcht de oorspronkelijke (pre-NAT) poort en werkt wel |
| 20 | Backendisolatie: de DROP-regel in DOCKER-USER krijgt `--ctdir ORIGINAL`; de RETURN-regel voor edge01 blijft ongewijzigd | De fix uit #19 matchte ook de antwoordpakketten van de container: `--ctorigdstport` geldt voor de hele verbinding, dus het SYN-ACK (bron 172.18.0.2) viel onder de DROP en verliet media01 nooit. Gevonden met tcpdump op media01 (SYN kwam binnen op ens18, werd via DNAT naar de container gestuurd, SYN-ACK verscheen op de bridge maar niet op ens18). Bewezen op 2026-12-06, ook na herstart: edge01 krijgt 200 OK, de pc krijgt een timeout, join.pixelpeak.test geeft 200 OK via Traefik. |
| 21 | Minecraft: image `itzg/minecraft-server:2026.9.2` (vastgepind), TYPE=VANILLA, VERSION=26.1.2, geen mods | Meest gebruikte, onderhouden image, geen eigen build nodig. Tag en Java 25 (Temurin 25.0.4) op game01 bevestigd, de server downloadt en start 26.1.2. De client moet dezelfde versie draaien (launcherprofiel PixelPeak-26.1.2). |
| 22 | Poort 25565 gepubliceerd als `25565:25565` (alle interfaces van game01), niet enkel op het labadres | STAPPENPLAN 015.4 vroeg enkel het labadres en tegelijk bereikbaarheid via Tailscale: dat sluit elkaar uit. game01 heeft alleen ens18 (lab) en tailscale0, dus dit dekt precies de twee bedoelde paden en vermijdt een opstartvolgorde-probleem met een bind op 100.68.78.106. Toegang wordt beperkt door de Tailscale-policy en de whitelist. Controle van de volledige poortinventaris volgt in 016. |
| 23 | Whitelist via `.env` (`MC_WHITELIST`) met `OVERRIDE_WHITELIST`, `.env` niet in Git | Spelersnamen buiten het compose-bestand, whitelist.json wordt bij elke start opnieuw opgebouwd. RCON is uit, dus de whitelist beheer je via de `.env`. |
| 24 | Split DNS: eigen records `game.pixelpeak.test` naar 10.20.27.173 (dnsmasq-lab) en 100.68.78.106 (dnsmasq-ts) | De wildcard `pixelpeak.test` wijst anders naar edge01, terwijl Minecraft op game01 draait. De specifiekere dnsmasq-regel wint van de wildcard (bewezen met dig en Resolve-DnsName op 2026-12-07; jellyfin bleef bij edge01). |
| 25 | Tweede Tailscale-node `bramlaptop-1` (GitHub-identiteit) naast `bramlaptop` (Google-identiteit) op dezelfde pc | Beide identiteiten zijn nodig voor de positieve (VPN-02) en negatieve (VPN-03) test. Een tweede Tailscale-profiel op dezelfde pc geeft een tweede node in het projecttailnet. Bij het aanmaken belandde de login tweemaal in het oude tailnet doordat de tailnetkeuze op de loginpagina gemist werd; werkwijze in `docs/access/tailscale-policy.md`. |

Nog te beslissen: interne DNS-oplossing is gekozen (dnsmasq, zie #16); HTTP vs HTTPS (TLS is bonus, sectie 13, nog niet opgepakt); kaarttool/renderer.

Nog openstaand/onzeker: zie `STATUS.md` voor actuele open problemen (de backendisolatie van media01:8081 is opgelost, zie #20).
