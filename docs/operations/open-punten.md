# Open punten

De nummers zijn dezelfde als in de rest van de documentatie.

**Punt 1, dnsmasq pidbestand:** `dnsmasq-lab` en `dnsmasq-ts` gebruiken hetzelfde pidbestand. Bij een herstart faalt de tweede soms even en systemd start hem opnieuw. Een eigen `pid-file` per dienst zou dit oplossen.

**Punt 7, InvalidAuthProvider:** elke SSO login geeft deze waarschuwing in de Jellyfin log. Inloggen en afspelen werken wel. Niet onderzocht.

**Punt 8, TLS:** de http router `auth` bestaat nog naast `auth-secure`. Mijn pc vertrouwt de CA niet. Certificaat en CA verlopen op 2027-12-10. De CA sleutel staat enkel op edge01.

**Punt 9, Applicatie pp-admin:** opgelost. Ze is gebonden aan `pp-it-admins` (decisions-log #46).

**Punt 10, Wachtwoordveld bij SSO gebruiker:** `pp-test-media` heeft in de Jellyfin database een ingevuld wachtwoordveld. Ik weet niet of je daarmee lokaal kunt inloggen.

Verder nog te doen:

- SEC-01: Proxmox host afschermen
