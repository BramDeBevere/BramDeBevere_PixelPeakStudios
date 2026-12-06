# VM-baseline (Debian 13)

## 1. VM in Proxmox
- ISO debian-13.7.0-amd64-netinst.iso (SHA-512 door Proxmox geverifieerd), opslag local-zfs
- VirtIO op vmbr0, Qemu Agent aan, ballooning uit, resources volgens resourcebudget
- Netwerkkaart tijdelijk loskoppelen (Hardware > net0 > Disconnect) vóór de eerste start,
  zodat de installer geen DHCP-adres kan nemen en het vaste adres laat invullen

## 2. Installatie
- Tekstinstaller ("Install", niet Graphical), English, Belgium, en_US.UTF-8, Belgian
- Handmatig netwerk (IP /16, gateway 10.20.0.1, DNS 10.20.0.1, domein lan); kaart opnieuw aansluiten na de domeinvraag
- Rootwachtwoord leeg laten (dan krijgt de gebruiker automatisch sudo)
- Guided, één partitie; alleen SSH server + standard system utilities (spatiebalk togglet, Enter = Continue)

## 3. Netwerk
Eerste edge01-installatie nam DHCP (10.20.234.94, buiten blok); handmatig hersteld in /etc/network/interfaces,
resolv.conf met nameserver 10.20.0.1, pakket dhcpcd-base verwijderd.

## 4. sudo (alleen nodig bij ingesteld rootwachtwoord)
su -; apt install sudo; usermod -aG sudo bram; opnieuw inloggen.

## 5. Updates, tijd, tekstmodus
sudo apt update && sudo apt full-upgrade -y
sudo timedatectl set-timezone Europe/Brussels
sudo systemctl set-default multi-user.target

## 6. SSH
ed25519-sleutel op de beheerpc, publieke sleutel in ~/.ssh/authorized_keys; /etc/ssh/sshd_config.d/10-hardening.conf
(wachtwoord-login uit, root uit). Test: ssh -o PubkeyAuthentication=no geeft "Permission denied (publickey)".

## 7. Docker (officiële apt-repository, geen get.docker.com-script)
Zie installatiecommando's in docs/architecture/decisions/. bram zit niet in groep docker, beheer via sudo docker.

## 8. Poortinventaris
sudo ss -tuln > ports-<vm>-baseline.txt (voor), -after-docker-clean.txt, -after-tailscale.txt (na).

## 9. Tailscale
curl -fsSL https://pkgs.tailscale.com/stable/debian/trixie.noarmor.gpg | sudo tee /usr/share/keyrings/tailscale-archive-keyring.gpg >/dev/null
curl -fsSL https://pkgs.tailscale.com/stable/debian/trixie.tailscale-keyring.list | sudo tee /etc/apt/sources.list.d/tailscale.list
sudo apt-get update && sudo apt-get install -y tailscale
sudo tailscale up --hostname=<vm> --advertise-tags=tag:<rol> --accept-dns=false

## 10. Traefik (edge01 only)
Zie `edge01/compose.yml`, `edge01/traefik/traefik.yml`, `edge01/traefik/dynamic.yml`. Static config (entrypoints,
file-provider) en dynamic config (routers/services per dienst) zijn bewust gescheiden bestanden.
Docker-provider is uitgeschakeld (zie decisions-log #18).

## 11. Split DNS (edge01 only)
Zie `edge01/dns/*`. Twee dnsmasq-instanties: `dnsmasq-lab` (labadres) en `dnsmasq-ts` (tailscale0).
Config en systemd-units staan in de repo; op de VM zelf staan ze op `/etc/dnsmasq-lab.conf`,
`/etc/dnsmasq-ts.conf` en `/etc/systemd/system/dnsmasq-*.service`.

## 12. Backendisolatie (DOCKER-USER, per backend-VM)
Voorbeeld media01 poort 8081 (join-page), alleen bereikbaar vanaf edge01 (10.20.27.171):
```
sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 8081 -j DROP
sudo iptables -I DOCKER-USER -p tcp -m conntrack --ctorigdstport 8081 -s 10.20.27.171 -j RETURN
sudo apt install -y iptables-persistent
sudo netfilter-persistent save
```
⚠ Status 2026-12-04: deze regels blokkeren momenteel OOK verkeer vanaf edge01 zelf (zou moeten worden toegelaten).
Oorzaak nog niet gevonden, zie STATUS.md en STAPPENPLAN.md stap 014 voor de openstaande diagnose.
Gebruik dit recept dus nog niet als "bewezen werkend" voor andere backendpoorten (game01 kaart/Minecraft, media01
Jellyfin/adminapp) totdat stap 014 is afgerond.
