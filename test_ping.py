import requests
import sys

BASE = 'http://127.0.0.1:5000'

endpoints = ['/', '/ping']

failed = []
for ep in endpoints:
    url = BASE + ep
    try:
        r = requests.get(url, timeout=3)
        print(f"GET {ep}: {r.status_code}")
        if r.status_code != 200:
            failed.append((ep, r.status_code))
    except Exception as e:
        print(f"GET {ep}: ERROR -> {e}")
        failed.append((ep, str(e)))

if failed:
    print('\nSome checks failed:')
    for f in failed:
        print(f)
    sys.exit(2)
else:
    print('\nAll checks passed')
    sys.exit(0)
