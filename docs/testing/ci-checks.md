# Controles in CI (bonus, stap 034.4)

## Wat

De workflow .github/workflows/checks.yml draait bij elke push en pull request:

- de drie Compose-bestanden moeten geldig zijn (met .env.example, zonder echte geheimen);
- scripts/check_config.py controleert vaste imageversies, toegelaten poorten, geen privileged,
  host-netwerk of docker.sock, geen databasepoort, Minecraft (RCON uit, online-mode, whitelist),
  Traefik-dashboard uit en geen .env-bestanden of private sleutels in Git.

## Beveiliging

De workflow heeft enkel leesrechten op de repo (contents: read), gebruikt geen secrets en
maakt geen verbinding met het lab.

## Test

- Positief: run checks #1 op commit dde964a is geslaagd (GitHub Actions, 2026-12-28).
- Negatief: op een kopie van de repo, buiten GitHub, gaven nginx:latest en de poort 8082:80
  in game01/compose.yml twee fouten en exitcode 1.

## Beperkingen

De controles lezen de bestanden in de repo, niet de draaiende VM's.
Een nieuwe poort moet bewust aan de lijst in check_config.py worden toegevoegd.
