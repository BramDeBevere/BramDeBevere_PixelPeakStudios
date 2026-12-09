# Enrollment en lifecycle

Status op 2026-12-09 (skelet uit stap 020, wordt in stap 021 afgewerkt). Eis: opdracht 6.6. Bewijs: `docs/operations/installation-runbook.md` sectie 19, beslissing #35 in de decisions-log.

## Toestandsketen

```text
uitgenodigd -> pending -> goedgekeurde groep(en) -> gedeactiveerd
```

## Overgangen

| Overgang | Wie voert ze uit | Auditevent (Events > Logs) | Toegang voor | Toegang na | Status |
|---|---|---|---|---|---|
| niets -> uitgenodigd | IT-beheerder, nu `akadmin`, via Directory > Invitations | Model created (de uitnodiging), gezien | geen account | geen account, enkel een eenmalige en kort geldige link bij de kandidaat | Getest (IAM-03) |
| uitgenodigd -> pending | de kandidaat zelf, via de flow `pp-enrollment` | Invitation used, Model deleted (de uitnodiging ruimt zichzelf op), Model created, Model updated, User was written to, alle gezien | geen account | inactief account in `pp-pending-players`, kan niet inloggen, geen applicaties, geen beheer | Getest (IAM-03, IAM-05 gedeeltelijk) |
| pending -> goedgekeurde groep(en) | IT-beheerder: account activeren en enkel de nodige groep(en) toekennen | ⚠ verwacht Model updated, niet genoteerd | inactief, geen toegang | actief, enkel de toegekende groep(en). Tailscale-groep en whitelist apart | Activeren gaf werkende login (gezien in 020.4), het auditevent ⚠ volgt in 021.1 |
| goedgekeurde groep(en) -> gedeactiveerd | IT-beheerder: groepen weghalen, account deactiveren, Tailscale en whitelist apart intrekken, sessies onderzoeken | ⚠ niet genoteerd | toegang volgens de groepen | geen login meer | Deactiveren gaf weer geen login (gezien in 020.4, Failed login). De rest volgt in 021.2 en 021.3 |

## Geweigerde uitnodigingen (IAM-04)

Een hergebruikte link, een verzonnen token en een verlopen uitnodiging geven alle drie Aanvraag is geweigerd en maken geen account aan (runbook sectie 19).

## Wat Authentik-groepen niet geven

Authentik-groepen geven geen Minecraft-netwerktoegang. Die komt uit de Tailscale-groep `group:minecraft-players` en de Minecraft-whitelist, apart toegekend en apart ingetrokken (eis 6.6 punt 6 en 7).

## Nog te doen in stap 021

1. De auditevents van goedkeuren en deactiveren opzoeken en hierboven invullen (021.1).
2. Offboarding testen: Authentik-groepen, Tailscale-groep en whitelist apart (021.2).
3. Bestaande en nieuwe sessies onderzoeken na deactivatie (021.3, IAM-06).
