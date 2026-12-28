"""Configuratie- en securitychecks op de repo (stap 034.4). Exitcode 1 bij een afwijking."""
import subprocess
import sys

import yaml

# Elke gepubliceerde poort moet hier staan. Een nieuwe poort is een bewuste wijziging.
PORTS = {
    "edge01/compose.yml": {"80:80", "443:443"},
    "media01/compose.yml": {
        "10.20.27.172:8081:80",
        "127.0.0.1:9000:9000",
        "10.20.27.172:9000:9000",
        "10.20.27.172:8096:8096",
        "10.20.27.172:8083:8080",
    },
    "game01/compose.yml": {"25565:25565", "10.20.27.173:8082:80"},
}
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def load(path):
    with open(path, encoding="utf-8") as handle:
        return yaml.safe_load(handle)


for path, allowed in PORTS.items():
    config = load(path)
    for name, service in config["services"].items():
        where = f"{path}: {name}"
        image = service.get("image", "")
        tag = image.rsplit("/", 1)[-1].partition(":")[2]
        check(tag not in ("", "latest"), f"{where}: image zonder vaste versie ({image})")
        check(not service.get("privileged"), f"{where}: privileged")
        check(service.get("network_mode") != "host", f"{where}: host-netwerk")
        for volume in service.get("volumes", []):
            check("docker.sock" not in str(volume), f"{where}: docker.sock gemount")
        for port in service.get("ports", []):
            check(str(port) in allowed, f"{where}: poort niet toegelaten ({port})")

media = load("media01/compose.yml")
check(not media["services"]["postgresql"].get("ports"), "database publiceert een poort")
check(media["networks"]["db"].get("internal") is True, "databasenetwerk is niet internal")

mc = load("game01/compose.yml")["services"]["minecraft"]["environment"]
for key, value in {"ENABLE_RCON": "false", "ONLINE_MODE": "TRUE",
                   "ENABLE_WHITELIST": "TRUE", "ENFORCE_WHITELIST": "TRUE"}.items():
    check(mc.get(key) == value, f"minecraft: {key} moet {value} zijn")

api = load("edge01/traefik/traefik.yml").get("api", {})
check(api.get("dashboard") is False, "Traefik-dashboard staat niet uit")
check(api.get("insecure") is False, "Traefik api.insecure staat niet uit")

marker = b"PRIVATE " + b"KEY-----"
files = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout
for name in files.decode("utf-8").split("\0"):
    if not name:
        continue
    base = name.rsplit("/", 1)[-1]
    check(not (base.endswith(".env") or base.endswith(".key")), f"{name}: geheim bestand in Git")
    with open(name, "rb") as handle:
        check(marker not in handle.read(), f"{name}: bevat een private sleutel")

for error in errors:
    print("FOUT:", error)
print(f"{len(errors)} fout(en)")
sys.exit(1 if errors else 0)
