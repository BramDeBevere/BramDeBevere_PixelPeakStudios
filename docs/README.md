# Documentatie

Nieuw in het project? Lees eerst [UITLEG.md](../UITLEG.md). Hieronder staat alle detaildocumentatie.

## Architectuur

| Document | Inhoud |
|---|---|
| [Overzicht](architecture/overview.md) | schema en de vijf verkeersketens |
| [Resourcebudget](architecture/resource-budget.md) | CPU, RAM en disk per VM |
| [Beslissingenlog](architecture/decisions/decisions-log.md) | elke keuze met reden |
| [Procesdossier](architecture/procesdossier.md) | bouwvolgorde, problemen, bronnen en slotvraag |
| [Bijdrage en reflectie](architecture/bijdrage-reflectie.md) | eigen werk en terugblik |
| [Verdediging](architecture/verdediging.md) | demoplan en negatieve tests |

## Netwerk

| Document | Inhoud |
|---|---|
| [IP-plan](network/ip-plan.md) | adressen |
| [Zones en toegangsmatrix](network/zones-access-matrix.md) | wie mag waarheen |

## Toegang en identiteit

| Document | Inhoud |
|---|---|
| [Tailscale-beleid](access/tailscale-policy.md) | VPN-regels, Split DNS en opruimplan |
| [Reverse proxy](access/reverse-proxy.md) | Traefik-routes |
| [Identiteits- en toegangsmatrix](access/identity-access-matrix.md) | groepen en testgebruikers |
| [Enrollment en lifecycle](access/enrollment-lifecycle.md) | van uitnodiging tot offboarding |
| [Namen in Authentik](access/authentik-namen.md) | wat elke naam betekent |
| [Break-glassaccount](access/break-glass.md) | noodtoegang |

## Beheer

| Document | Inhoud |
|---|---|
| [Installatierunbook](operations/installation-runbook.md) | stap voor stap, met bewijs |
| [Incidentrapport](operations/incident-report.md) | backendisolatie |
| [Moeilijkheden](operations/moeilijkheden.md) | problemen en oplossingen |

## Testen

| Document | Inhoud |
|---|---|
| [Acceptatietests](testing/acceptance-tests.md) | de 28 verplichte tests |
| [Risicoregister](testing/risk-register.md) | restrisico's |
| [CI- en policytests](testing/ci-checks.md) | automatische controles |

## Projectopvolging

Zie [project/](project/README.md): status, stappenplan en historiek.
