# CI- en policytests (bonus)

## Controles in CI (bonus, stap 034.4)

### Wat

De workflow .github/workflows/checks.yml draait bij elke push en pull request:

- de drie Compose-bestanden moeten geldig zijn (met .env.example, zonder echte geheimen);
- scripts/check_config.py controleert vaste imageversies, toegelaten poorten, geen privileged,
  host-netwerk of docker.sock, geen databasepoort, Minecraft (RCON uit, online-mode, whitelist),
  Traefik-dashboard uit en geen .env-bestanden of private sleutels in Git.

### Beveiliging

De workflow heeft enkel leesrechten op de repo (contents: read), gebruikt geen secrets en
maakt geen verbinding met het lab.

### Test

- Positief: run checks #1 op commit dde964a is geslaagd (GitHub Actions, 2026-12-28).
- Negatief: op een kopie van de repo, buiten GitHub, gaven nginx:latest en de poort 8082:80
  in game01/compose.yml twee fouten en exitcode 1.

### Beperkingen

De controles lezen de bestanden in de repo, niet de draaiende VM's.
Een nieuwe poort moet bewust aan de lijst in check_config.py worden toegevoegd.

## Policytests voor verboden toegang (bonus, stap 034.5)

### Wat

- scripts/test_policy.py (in CI): kaart en adminapp houden forward auth, geen onbekende
  Traefik-route, en de Tailscale-policy in docs/access/tailscale-policy.md geeft niet meer
  toegang dan voorzien.
- scripts/test_policy_live.py (handmatig): probeert vanaf media01 of game01 SSH en de
  backendpoorten te bereiken, en admin en kaart zonder login of met valse headers.

Uitvoeren vanaf de pc, in de map van de repo:

    Get-Content -Raw scripts\test_policy_live.py | ssh bram@10.20.27.172 python3 -
    Get-Content -Raw scripts\test_policy_live.py | ssh bram@10.20.27.173 python3 -

### Test (2026-12-28)

- CI: de run op commit 369824b is geslaagd.
- Live: media01 9 van 9 PASS, game01 12 van 12 PASS.
- Negatief: op een kopie, buiten GitHub, gaven een kaartroute zonder forward auth en tcp:22
  in de Tailscale-policy twee fouten en exitcode 1.

### Beperkingen

De CI-test leest de gedocumenteerde Tailscale-policy, niet de live console.
De live test kijkt niet naar de Proxmox-host (SEC-01, issue T-01) en niet naar het Tailscale-pad.
