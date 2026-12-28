"""Live negatieve tests (stap 034.5). Uitvoeren op media01 of game01, nooit op edge01."""
import http.client
import socket
import sys

EDGE, MEDIA, GAME = "10.20.27.171", "10.20.27.172", "10.20.27.173"
CLOSED = [(EDGE, 22), (MEDIA, 22), (GAME, 22), (GAME, 25575), (MEDIA, 5432),
          (MEDIA, 8081), (MEDIA, 8083), (MEDIA, 8096), (MEDIA, 9000), (GAME, 8082)]
results = []


def report(ok, message):
    results.append(ok)
    print("PASS" if ok else "FAIL", message)


def own_address():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
        probe.connect((EDGE, 80))
        return probe.getsockname()[0]


def is_open(host, port):
    try:
        with socket.create_connection((host, port), timeout=3):
            return True
    except OSError:
        return False


def status(host, headers):
    connection = http.client.HTTPConnection(EDGE, 80, timeout=10)
    try:
        connection.request("GET", "/", headers={"Host": host, **headers})
        return connection.getresponse().status
    except OSError as error:
        return str(error)
    finally:
        connection.close()


me = own_address()
if me not in (MEDIA, GAME):
    sys.exit(f"Niet uitvoeren vanaf {me}: enkel media01 of game01")
print("Bron:", me)

# Controle vooraf: zonder deze 200 bewijst een dichte poort niets.
code = status("join.pixelpeak.test", {})
report(code == 200, f"join via Traefik geeft 200 (kreeg {code})")

for host, port in CLOSED:
    if host != me:
        report(not is_open(host, port), f"{host}:{port} is dicht")

fake = {"X-authentik-username": "akadmin", "X-authentik-groups": "pp-it-admins|pp-map-viewers"}
for name in ("admin.pixelpeak.test", "map.pixelpeak.test"):
    for label, headers in (("zonder login", {}), ("met valse headers", fake)):
        code = status(name, headers)
        report(code == 302, f"{name} {label} geeft 302 (kreeg {code})")

print(f"{results.count(False)} FAIL van {len(results)}")
sys.exit(1 if False in results else 0)
