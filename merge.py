# Spojí české a slovenské súbory do jedného guide.xml.gz a napíše report.txt
import gzip, os, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(__file__))
tv = ET.Element("tv")
ids, progs, lines = set(), 0, []
if os.path.exists("work/filter_report.txt"):
    lines.append(open("work/filter_report.txt", encoding="utf-8").read())
for f in ("work/cz.xml", "work/sk.xml"):
    if not os.path.exists(f):
        lines.append(f"{f}: chýba (sťahovanie zlyhalo)"); continue
    try: root = ET.parse(f).getroot()
    except Exception as e:
        lines.append(f"{f}: chyba {e}"); continue
    n = 0
    for el in root:
        if el.tag == "channel":
            if el.get("id") in ids: continue
            ids.add(el.get("id")); tv.append(el)
        elif el.tag == "programme":
            tv.append(el); n += 1
    progs += n; lines.append(f"{f}: relácií {n}")
lines.append(f"Spolu staníc {len(ids)}, relácií {progs}")
if progs == 0:
    print("\n".join(lines)); sys.exit("Žiadne relácie – súbor sa neprepíše")
data = ET.tostring(tv, encoding="utf-8", xml_declaration=True)
with gzip.open("guide.xml.gz", "wb") as g: g.write(data)
open("report.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines))
