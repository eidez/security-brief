import brief

print("set spec used by brief:", "cs:" + "cs.CR".replace(".", ":"))

# direct call as brief would
try:
    out = brief.arxiv_oai("cs.CR", 5)
    print("arxiv_oai cs.CR ->", len(out))
    for p in out[:3]:
        print("  ", p["id"], p["published"], p["title"][:60])
except Exception as e:
    print("ERR cs.CR", type(e).__name__, e)

try:
    out = brief.arxiv_oai("cs.DC", 5)
    print("arxiv_oai cs.DC ->", len(out))
except Exception as e:
    print("ERR cs.DC", type(e).__name__, e)
