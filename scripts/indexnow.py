import argparse
import json
import re
import secrets
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

def payload(origin, key, urls):
    parts = urlsplit(origin)
    if parts.scheme != "https" or not parts.hostname or parts.username:
        raise ValueError("Use the public HTTPS origin")
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}", key):
        raise ValueError("Invalid IndexNow verification key")
    urls = list(dict.fromkeys(urls))
    if not 1 <= len(urls) <= 10000:
        raise ValueError("Provide 1 to 10,000 changed URLs")
    if any((urlsplit(url).scheme, urlsplit(url).netloc) != (parts.scheme, parts.netloc) for url in urls):
        raise ValueError("All URLs must belong to the public origin")
    return dict(host=parts.hostname, key=key, keyLocation=f"{origin.rstrip('/')}/{key}.txt", urlList=urls)

def submit(data):
    request = Request("https://api.indexnow.org/indexnow", data=json.dumps(data).encode(),
                      headers={"Content-Type": "application/json; charset=utf-8"})
    with urlopen(request, timeout=10) as response:
        return response.status

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--new-key", action="store_true")
    parser.add_argument("--origin")
    parser.add_argument("--key")
    parser.add_argument("--submit", action="store_true")
    parser.add_argument("urls", nargs="*")
    args = parser.parse_args()
    if args.new_key:
        print(secrets.token_hex(16))
    else:
        data = payload(args.origin, args.key, args.urls)
        print(submit(data) if args.submit else json.dumps(data, indent=2))
