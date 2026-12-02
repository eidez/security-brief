import xml.etree.ElementTree as ET

raw = open("_oai_sample.xml", "rb").read()
root = ET.fromstring(raw)
OAI_NS = "{http://www.openarchives.org/OAI/2.0/}"
recs = list(root.iter(OAI_NS + "record"))
md = recs[0].find(OAI_NS + "metadata")
print("metadata children:", [c.tag for c in md])
for c in md:
    print("  ", c.tag, len(list(c)))
    for d in list(c)[:3]:
        print("     ", d.tag, repr((d.text or "")[:60]))
