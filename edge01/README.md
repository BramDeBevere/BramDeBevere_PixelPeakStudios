# edge01 (10.20.27.171)

De voordeur van het lab.

| Bestand | Wat | Pad op edge01 |
|---|---|---|
| `compose.yml` | Traefik en statuspagina | `~/traefik/compose.yml` |
| `traefik/traefik.yml` | Vaste configuratie (herstart nodig na wijziging) | `/etc/traefik/traefik.yml` |
| `traefik/dynamic.yml` | Routes (wordt automatisch ingelezen) | `/etc/traefik/dynamic/dynamic.yml` |
| `dns/dnsmasq-lab.*` | DNS voor labclients | `/etc/dnsmasq-lab.conf` en systemd |
| `dns/dnsmasq-ts.*` | DNS voor Tailscale-clients | `/etc/dnsmasq-ts.conf` en systemd |
| `tls/pp-ca.crt` | Openbaar CA-certificaat (geen sleutel) | sleutels enkel op edge01 |

Meer uitleg: [reverse proxy](../docs/access/reverse-proxy.md).
