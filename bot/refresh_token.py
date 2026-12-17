"""Продлевает долгоживущий токен Threads (живёт 60 дней) и печатает новый в stdout."""
import os
import sys

import requests

r = requests.get(
    "https://graph.threads.net/refresh_access_token",
    params={"grant_type": "th_refresh_token", "access_token": os.environ["THREADS_ACCESS_TOKEN"]},
    timeout=30,
)
if r.status_code != 200:
    print(f"refresh failed: {r.status_code} {r.text}", file=sys.stderr)
    sys.exit(1)
print(r.json()["access_token"])
