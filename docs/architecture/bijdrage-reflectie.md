# Bijdrage en reflectie van Bram De Bevere

## Bijdrage

Ik heb dit project alleen gemaakt (decisions-log #50). Alles is dus mijn verantwoordelijkheid:

- Proxmox VM's en basisinstallatie
- netwerk, DNS en Tailscale
- Traefik en afscherming van de backends
- Authentik, Jellyfin, adminapp en uitnodigingspagina
- Minecraft en wereldkaart
- testen en documentatie

Ik gebruikte een AI-chatassistent voor stappen, commando's, foutzoeken en documentatie.

## Bestede tijd

Ongeveer 35 uur. De opdracht rekent op 25 tot 30 uur.

## Reflectie

Van de 28 testen slagen er 27. SEC-01 faalt omdat een gast de Proxmox host nog kan bereiken.

Het moeilijkste was het afschermen van de backends. Docker vertaalt de poort al voor mijn firewallregel. Mijn eerste regel werkte daarom niet en de tweede blokkeerde ook de antwoorden. Met `--ctdir ORIGINAL` was het opgelost.

De Jellyfin plugin eiste HTTPS. Daardoor moest ik tijdens de koppeling nog een eigen CA maken.

Ik leerde ook dat je eerst moet nagaan of een test wel klopt. Proxmox leek bereikbaar als gewone medewerker maar mijn labtunnel stond nog aan.

In productie zou ik eerst back-ups maken en het terugzetten testen. Daarna zou ik Authentik dubbel opzetten en Jellyfin sessies intrekken bij offboarding.
