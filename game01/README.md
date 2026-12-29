# game01 (10.20.27.173): Minecraft en wereldkaart

Machine: `game01`, 10.20.27.173 (Tailscale 100.68.78.106). Beslissingen: `docs/architecture/decisions/decisions-log.md` #21 t.e.m. #24. Bewijs en tests: `docs/operations/installation-runbook.md` sectie 13.

## Bestanden

- `compose.yml`: de Minecraft-server (image `itzg/minecraft-server:2026.9.2`, Minecraft 26.1.2 vanilla, Java 25) en de kaartwebserver.
- `world-map/`: `generate_map.py` maakt de kaart, `public/` wordt getoond op `map.pixelpeak.test`.
- `.env` (staat alleen op game01, niet in Git): `MC_WHITELIST=naam1,naam2`. Voorbeeld in `../.env.example`.

## Gebruik (op game01, in `~/game01`)

- Starten of bijwerken na een wijziging: `sudo docker compose up -d`
- Logs: `sudo docker logs --tail 20 minecraft`
- Stoppen: `sudo docker compose down`. Gebruik **nooit** `docker compose down -v`: dat verwijdert het volume `game01_mc-data` en dus de wereld.
- De client moet versie 26.1.2 draaien en verbindt met `game.pixelpeak.test:25565` (via Tailscale als lid van `group:minecraft-players`).
- Een nieuwe speler toevoegen: zijn naam aan `MC_WHITELIST` in de `.env` toevoegen en `sudo docker compose up -d` opnieuw uitvoeren. RCON staat uit, dus er is geen andere weg.

## Bekend

- Er is nog geen back-upprocedure voor het volume ingericht.
- De hoeveelheid vrije ruimte op de root-schijf (12 GB) is beperkt; de wereld groeit.

## Firewall (stap 018)

- De wereldkaart (container `worldmap`, poort 8082) is enkel bereikbaar vanaf edge01 (10.20.27.171). De regels staan in de `DOCKER-USER`-keten en zijn opgeslagen met `netfilter-persistent` (pakket `iptables-persistent`).
- Controle op game01: `sudo iptables -S DOCKER-USER` moet de RETURN-regel voor 10.20.27.171 tonen en daarna de DROP-regel, beide voor poort 8082.
- Recept en bewijs: `docs/operations/installation-runbook.md` sectie 15, beslissing: decisions-log #29.
