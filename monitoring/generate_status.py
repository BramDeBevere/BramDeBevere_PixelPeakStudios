"""Schrijft de statuspagina (stap 034.6): enkel dienstnaam, OK of STORING en het tijdstip."""
import os
import socket
import time
import urllib.request

HTTP = {
    "Uitnodigingspagina": "http://10.20.27.172:8081/",
    "Aanmelden (Authentik)": "http://10.20.27.172:9000/-/health/ready/",
    "Jellyfin": "http://10.20.27.172:8096/health",
    "Adminapp": "http://10.20.27.172:8083/healthz",
    "Wereldkaart": "http://10.20.27.173:8082/",
}
TARGET = os.environ.get("STATUS_FILE", "/srv/pp-status/index.html")


def http_ok(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return 200 <= response.status < 300
    except OSError:
        return False


def tcp_ok(host, port):
    try:
        with socket.create_connection((host, port), timeout=5):
            return True
    except OSError:
        return False


results = [(name, http_ok(url)) for name, url in HTTP.items()]
results.append(("Minecraft", tcp_ok("10.20.27.173", 25565)))
rows = "".join(f"<tr><td>{name}</td><td>{'OK' if ok else 'STORING'}</td></tr>" for name, ok in results)
page = (
    '<!doctype html><html lang="nl"><head><meta charset="utf-8">'
    '<meta http-equiv="refresh" content="60"><title>PixelPeak status</title></head>'
    f"<body><h1>PixelPeak status</h1><table>{rows}</table>"
    f"<p>Gemeten op {time.strftime('%Y-%m-%d %H:%M:%S %Z')}</p></body></html>\n"
)
with open(TARGET + ".tmp", "w", encoding="utf-8") as handle:
    handle.write(page)
os.chmod(TARGET + ".tmp", 0o644)
os.replace(TARGET + ".tmp", TARGET)
print(" ".join(f"{name}={'OK' if ok else 'STORING'}" for name, ok in results))
