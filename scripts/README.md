# Scripts

| Script | Wat het doet | Waar uitvoeren |
|---|---|---|
| `check_config.py` | Vaste imageversies, toegelaten poorten, geen geheimen in Git | CI, of in de repo-map (vereist PyYAML en Git) |
| `test_policy.py` | Controleert Traefik-routes en Tailscale-policy | CI, of in de repo-map (vereist PyYAML) |
| `test_policy_live.py` | Negatieve tests tegen het echte lab | op `media01` of `game01`, nooit op `edge01` |

Uitleg en resultaten: [ci-checks](../docs/testing/ci-checks.md).
