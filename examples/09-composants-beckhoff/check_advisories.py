"""Match Beckhoff CSAF advisories against the components of delivered machines.

Usage: python3 check_advisories.py inventory.json [YYYY-MM-DD]
"""
import json
import sys
import urllib.request

AFFECTED = ("known_affected", "first_affected", "last_affected")
FEED = "https://beckhoff.csaf-tp.certvde.com/.well-known/csaf/white/csaf-feed-tlp-white.json"


def get_json(url):
    with urllib.request.urlopen(url, timeout=30) as resp:
        return json.load(resp)


def product_names(branches, prefix=""):
    """Map each CSAF product_id to its full name, e.g. 'Beckhoff Software ... TwinCAT 3.1 driver x64 3.1.0.2364'."""
    names = {}
    for b in branches:
        name = f"{prefix} {b['name']}".strip()
        if "product" in b:
            names[b["product"]["product_id"]] = name
        names.update(product_names(b.get("branches", []), name))
    return names


def main():
    with open(sys.argv[1]) as f:
        inventory = json.load(f)
    since = sys.argv[2] if len(sys.argv) > 2 else ""
    for entry in get_json(FEED)["feed"]["entry"]:
        if entry["updated"][:10] < since:
            continue
        adv = get_json(entry["content"]["src"])
        names = product_names(adv["product_tree"].get("branches", []))
        affected = {names.get(pid, pid)
                    for v in adv["vulnerabilities"]
                    for status in AFFECTED
                    for pid in v.get("product_status", {}).get(status, [])}
        cves = sorted({v["cve"] for v in adv["vulnerabilities"] if "cve" in v})
        # ponytail: substring match on product names, no version-range check; triage decides
        hits = sorted(m for m, parts in inventory.items()
                      if any(p.lower() in a.lower() for p in parts for a in affected))
        if hits:
            print(f"{entry['id']}  {entry['updated'][:10]}  {entry['title']}")
            print(f"  CVE : {', '.join(cves) or '-'}")
            print(f"  Machines à trier : {', '.join(hits)}")


if __name__ == "__main__":
    main()
