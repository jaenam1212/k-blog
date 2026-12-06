#!/usr/bin/env python3
"""Upload local product images to the public `post-images` bucket (upsert)."""
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BUCKET = "post-images"
BASE = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object"


def env(name):
    if os.environ.get(name):
        return os.environ[name]
    for line in open(os.path.join(HERE, ".env.local"), encoding="utf-8"):
        if line.startswith(name + "="):
            return line.split("=", 1)[1].strip()
    raise SystemExit(f"{name} missing")


KEY = env("SUPABASE_SERVICE_ROLE_KEY")
headers = {"apikey": KEY, "x-upsert": "true"}
if KEY.startswith("eyJ"):
    headers["Authorization"] = f"Bearer {KEY}"

for path in sys.argv[1:]:
    name = os.path.basename(path)
    data = open(path, "rb").read()
    ctype = "image/png" if name.lower().endswith(".png") else "image/jpeg"
    req = urllib.request.Request(
        f"{BASE}/{BUCKET}/{name}", data=data, method="POST",
        headers={**headers, "Content-Type": ctype, "cache-control": "max-age=31536000"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            print(f"[+] {name} ({r.status})")
    except urllib.error.HTTPError as e:
        print(f"[-] {name} {e.code} {e.read()[:200]}")
