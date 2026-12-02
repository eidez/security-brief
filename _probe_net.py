import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"}
u = "https://arxiv.org/list/cs.CR/recent"
req = urllib.request.Request(u, headers=UA)
with urllib.request.urlopen(req, timeout=30) as r:
    b = r.read()
from pathlib import Path
p = Path(__file__).with_name("_list_cr.html")
p.write_bytes(b)
print(len(b), p)
