"""Waarschuwt bij hoog CPU-, RAM- of diskgebruik (stap 034.3). Exitcode 1 bij een waarschuwing."""
import os
import shutil
import socket
import sys


def limit(name):
    return float(os.environ.get(name, "85"))


def memory_percent():
    values = {}
    with open("/proc/meminfo", encoding="ascii") as handle:
        for line in handle:
            key, rest = line.split(":", 1)
            values[key] = int(rest.split()[0])
    return 100 * (1 - values["MemAvailable"] / values["MemTotal"])


disk = shutil.disk_usage("/")
measured = [
    # CPU: gemiddelde load van de laatste 5 minuten per vCPU
    ("CPU", 100 * os.getloadavg()[1] / os.cpu_count(), limit("WARN_CPU")),
    ("RAM", memory_percent(), limit("WARN_RAM")),
    ("DISK", 100 * disk.used / (disk.used + disk.free), limit("WARN_DISK")),
]
warned = False
print(socket.gethostname(), " ".join(f"{name}={value:.0f}%" for name, value, _ in measured))
for name, value, maximum in measured:
    if value >= maximum:
        warned = True
        # <4> = prioriteit "warning" in journald
        print(f"<4>WAARSCHUWING {name}: {value:.0f}% (drempel {maximum:.0f}%)")
sys.exit(1 if warned else 0)
