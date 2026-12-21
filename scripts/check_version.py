import json
import sys
import urllib.request

url, expected = sys.argv[1], sys.argv[2]

with urllib.request.urlopen(url, timeout=10) as response:
    data = json.load(response)

running = data.get("version")
if running == expected:
    print(f"OK: {url} runs {running}")
else:
    print(f"FAIL: {url} runs {running}, expected {expected}")
    sys.exit(1)
