# Authentik overzicht

Uitgelezen op 2026-12-31 met `ak shell` op media01. Enkel namen, geen geheimen.

## Groepen

`authentik Admins`, `authentik Agent-Users`, `authentik Read-only`, `pp-it-admins`, `pp-map-viewers`, `pp-media-users`, `pp-pending-players`, `pp-playtesters`

## Applicaties

| Applicatie | Provider | Gebonden groep |
|---|---|---|
| pp-admin | pp-admin | pp-it-admins |
| pp-jellyfin | pp-jellyfin | pp-media-users |
| pp-map | pp-map | pp-map-viewers |

## Flows en stages

| Flow | Volgorde | Stage |
|---|---|---|
| default-authentication-flow | 10 | default-authentication-identification |
| default-authentication-flow | 20 | default-authentication-password |
| default-authentication-flow | 30 | default-authentication-mfa-validation |
| default-authentication-flow | 100 | default-authentication-login |
| pp-admin-authorization | 10 | pp-admin-mfa |
| pp-enrollment | 10 | pp-enrollment-invitation |
| pp-enrollment | 20 | pp-enrollment-prompt |
| pp-enrollment | 30 | pp-enrollment-write |

De andere standaardflows van Authentik heb ik niet aangepast voor dit project en staan hier niet.
