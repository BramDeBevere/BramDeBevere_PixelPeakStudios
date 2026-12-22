# Incidentrapport: backendisolatie blokkeerde ook toegelaten verkeer (stap 014)

Datum: 2026-12-06. Machine: media01 (10.20.27.172). Status: opgelost.
Lagen: labnetwerk, Linux-firewall (iptables en conntrack), Docker-NAT en de webbackend achter Traefik.

## 1. Symptoom en impact

Poort 8081 op media01 (uitnodigingspagina) moest enkel bereikbaar zijn voor edge01 (10.20.27.171).
Na de tweede versie van de firewallregels werd de pc (10.21.2.100) terecht geweigerd, maar edge01 kreeg ook een
timeout. De teller van de RETURN-regel voor edge01 liep wel op.
Impact: de toegelaten weg naar de backend was dicht. Afgeleid, niet apart gemeten: join.pixelpeak.test
via Traefik kon de pagina in die toestand niet ophalen. Het ging om een labomgeving zonder echte gebruikers.

## 2. Verwachte werking

edge01 krijgt HTTP 200 op http://10.20.27.172:8081/. Elke andere bron krijgt geen verbinding (WEB-02).
Bezoekers komen binnen via Traefik op edge01.

## 3. Hypothesen in logische volgorde

| Nr | Hypothese | Uitkomst |
|---|---|---|
| 1 | De regel met --dport 8081 matcht niet, omdat Docker de poort eerder vertaalt (DNAT) | Juist. Verklaart waarom de eerste poging niet werkte |
| 2 | Het pakket van edge01 bereikt media01 niet (routing of firewall op edge01) | Verworpen: tcpdump toonde het SYN-pakket op ens18 |
| 3 | De FORWARD-keten of de ACCEPT-regel van Docker houdt het verkeer tegen | Niet de oorzaak: enkel de DROP-regel aanpassen loste het op |
| 4 | iptables-nft en de conntrack-match gedragen zich anders dan verwacht | Niet de oorzaak: de match werkte zoals conntrack bedoeld is |
| 5 | Dubbele of verkeerd geordende regels na netfilter-persistent save | Niet apart vastgelegd. De fix en de test na herstart tonen de juiste volgorde |
| 6 | De DROP-regel matcht ook de antwoordpakketten van de container | Bevestigd: dit was de oorzaak |

## 4. Gebruikte commando's, logs en events

Eerste poging (mislukt): een DROP-regel in DOCKER-USER met -p tcp --dport 8081.
Tweede poging: -m conntrack --ctorigdstport 8081, met RETURN voor 10.20.27.171 en DROP voor de rest.

Diagnosecommando's op media01, zoals klaargezet in STATUS.md (commit b07dea0):

    sudo timeout 10 tcpdump -ni any port 8081 -c 20
    sudo iptables -L FORWARD -n -v --line-numbers | head -10
    sudo iptables -V

Waarneming (decisions-log #20): het SYN-pakket kwam binnen op ens18 en ging via DNAT naar de container.
Het SYN-ACK van de container (172.18.0.2) verscheen op de Docker-bridge, maar niet op ens18.
Beperking: de ruwe uitvoer van deze commando's is niet bewaard.

## 5. Root cause

Er waren twee fouten na elkaar.

1. Docker voert DNAT uit voor de DOCKER-USER-keten. Daar is de bestemmingspoort al de containerpoort 80,
   dus --dport 8081 kan nooit matchen.
2. --ctorigdstport geldt voor de hele verbinding, ook voor de antwoordrichting. De RETURN-regel keek naar
   bron 10.20.27.171 en liet dus enkel de heenweg door. Het antwoord had een containeradres als bron en viel
   onder de DROP.

## 6. Oplossing

De DROP-regel kreeg --ctdir ORIGINAL, zodat ze enkel de heenrichting blokkeert. De RETURN-regel bleef gelijk.

    -A DOCKER-USER -s 10.20.27.171/32 -p tcp -m conntrack --ctorigdstport 8081 -j RETURN
    -A DOCKER-USER -p tcp -m conntrack --ctorigdstport 8081 --ctdir ORIGINAL -j DROP

De regels zijn bewaard met netfilter-persistent save.

## 7. Postchecks

Uitgevoerd op 2026-12-06, na een herstart van media01:

| Test | Vanaf | Resultaat |
|---|---|---|
| Toegelaten backendverkeer | edge01 | HTTP 200 |
| Verboden backendverkeer (WEB-02) | pc bramlaptop | geen antwoord, curl exitcode 28 |
| Via DNS en Traefik (WEB-01) | pc bramlaptop | HTTP 200 |

Bewijs: docs/operations/installation-runbook.md sectie 12.

## 8. Preventieve maatregel

Het werkende recept staat met uitleg in runbook sectie 12, als vast patroon voor elke afgeschermde backendpoort:
--ctorigdstport voor de gepubliceerde poort en --ctdir ORIGINAL bij de DROP.

## 9. Preventieve opvolging

Al gedaan: het recept is hergebruikt en getest voor de wereldkaart (8082, runbook sectie 15), de adminapp
(8083, sectie 26) en Jellyfin (8096, sectie 32), telkens met een toegelaten en een geweigerde bron.

Werkafspraak voor later: test elke nieuwe of gewijzigde regel met beide richtingen (mag wel, mag niet) en
herhaal dat na een herstart van de VM. Een oplopende teller is geen bewijs dat de verbinding werkt.
Bewaar bij een volgend incident de ruwe uitvoer van de diagnose.
