import requests

DOMAINS = ["example.com", "google.com"]

def fetch_certificates(domain):
    url = f"https://crt.sh/?q={domain}&output=json"
    r = requests.get(url, timeout=30)
    if r.status_code != 200:
        return []
    return r.json()

def run_monitor():
    results = []
    for domain in DOMAINS:
        for c in fetch_certificates(domain)[:3]:
            results.append({
                "domain": domain,
                "issuer": c.get("issuer_name"),
                "names": c.get("name_value")
            })
    return results
