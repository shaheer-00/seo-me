import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit

def generate(data):
    origin = data["origin"].rstrip("/")
    parts = urlsplit(origin)
    if parts.scheme != "https" or not parts.hostname or parts.path or parts.query or parts.fragment:
        raise ValueError("Use the canonical HTTPS origin")
    name = data["name"].strip()
    if not name:
        raise ValueError("Supply the organization's real name")
    org_id = origin + "/#organization"
    organization = {"@type": "Organization", "@id": org_id, "name": name, "url": origin}
    if data.get("address_confirmed") and data.get("address"):
        organization["@type"] = ["Organization", "LocalBusiness"]
        organization["address"] = {"@type": "PostalAddress", **{
            key: data["address"][key] for key in (
                "streetAddress", "addressLocality", "addressRegion", "postalCode", "addressCountry"
            ) if data["address"].get(key)
        }}
    graph = [organization, {"@type": "WebSite", "@id": origin + "/#website", "url": origin,
                            "name": data.get("site_name") or name, "publisher": {"@id": org_id}}]
    if data.get("breadcrumbs"):
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": index, "name": crumb["name"], "item": crumb["url"]}
            for index, crumb in enumerate(data["breadcrumbs"], 1)
        ]})
    return {"@context": "https://schema.org", "@graph": graph}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    data = json.loads(args.inventory.read_text(encoding="utf-8"))
    print(json.dumps(generate(data), ensure_ascii=False, indent=2).replace("<", "\\u003c"))
