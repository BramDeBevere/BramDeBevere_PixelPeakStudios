"""Policytests op de repo (stap 034.5): verboden toegang moet verboden blijven."""
import json
import re
import sys

import yaml

errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


with open("edge01/traefik/dynamic.yml", encoding="utf-8") as handle:
    http = yaml.safe_load(handle)["http"]
routers = http["routers"]

known = {"join", "map", "map-outpost", "auth", "auth-secure", "jellyfin", "admin", "admin-outpost", "status"}
check(set(routers) == known, f"onbekende of ontbrekende route: {sorted(set(routers) ^ known)}")
for name, router in routers.items():
    protected = "map.pixelpeak.test" in router["rule"] or "admin.pixelpeak.test" in router["rule"]
    if not protected:
        continue
    if "/outpost.goauthentik.io/" in router["rule"]:
        check(router["service"] == "auth-svc", f"{name}: outpostroute wijst niet naar Authentik")
    else:
        check("admin-auth" in (router.get("middlewares") or []), f"{name}: forward auth ontbreekt")
ranges = http["middlewares"]["status-allow"]["ipAllowList"]["sourceRange"]
check("status-allow" in (routers["status"].get("middlewares") or []), "status: IP-filter ontbreekt")
check(all(item.endswith("/32") for item in ranges), "status: IP-filter is te breed")
address = http["middlewares"]["admin-auth"]["forwardAuth"]["address"]
check(address.endswith("/outpost.goauthentik.io/auth/traefik"), "forwardAuth wijst niet naar de outpost")

with open("docs/access/tailscale-policy.md", encoding="utf-8") as handle:
    blocks = re.findall(r"```[a-z]*\r?\n(.*?)```", handle.read(), re.S)
text = next(block for block in blocks if '"grants"' in block)
text = re.sub(r"//[^\n]*", "", text)
text = re.sub(r",(\s*[}\]])", r"\1", text)
policy = json.loads(text)

allowed = {
    ("autogroup:member", "tag:edge"): {"tcp:80", "tcp:443", "tcp:53", "udp:53"},
    ("group:minecraft-players", "tag:game"): {"tcp:25565"},
}
for grant in policy["grants"]:
    for src in grant["src"]:
        for dst in grant["dst"]:
            extra = set(grant["ip"]) - allowed.get((src, dst), set())
            check(not extra, f"Tailscale: {src} naar {dst} mag niet: {sorted(extra)}")
check(not policy.get("acls"), "Tailscale: oude acls-regels aanwezig")
check(not policy.get("ssh"), "Tailscale SSH staat niet uit")

for error in errors:
    print("FOUT:", error)
print(f"{len(errors)} fout(en)")
sys.exit(1 if errors else 0)
