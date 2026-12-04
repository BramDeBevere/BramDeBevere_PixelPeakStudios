# Beslissingenlogboek

| # | Beslissing | Reden |
|---|---|---|
| 1 | Debian 13.7.0 netinst, tekstinstaller, één partitie (geen LVM/encryptie), alleen SSH server + standard system utilities | Kleine VM's, minimale software (eis 6.1.6), geen desktop |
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

Nog te beslissen: interne DNS/Split-DNS-software op edge01, HTTP vs HTTPS, Minecraft-image/versie, kaarttool, technische afdwinging van backendisolatie.
