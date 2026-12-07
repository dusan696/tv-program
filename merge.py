# Spojí všetky stiahnuté súbory do jedného guide.xml.gz, odstráni duplicity a napíše report.txt
import gzip, os, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(__file__))
from names import norm

tv = ET.Element("tv")
lines, seen_ch, seen_prog = [], set(), set()
if os.path.exists("work/filter_report.txt"):
    lines.append(open("work/filter_report.txt", encoding="utf-8").read())
total = 0
for f in ("work/a.xml", "work/b.xml", "work/c.xml"):
    if not os.path.exists(f):
        lines.append(f"{f}: chýba (sťahovanie zlyhalo)"); continue
    try: root = ET.parse(f).getroot()
    except Exception as e:
        lines.append(f"{f}: chyba {e}"); continue
    names, n = {}, 0
    for el in root:
        if el.tag == "channel":
            dn = el.findtext("display-name") or ""
            names[el.get("id")] = norm(dn)
            if norm(dn) not in seen_ch:
                seen_ch.add(norm(dn)); tv.append(el)
    for el in root:
        if el.tag != "programme": continue
        key = (names.get(el.get("channel"), el.get("channel")), el.get("start"))
        if key in seen_prog: continue
        seen_prog.add(key); tv.append(el); n += 1
    total += n; lines.append(f"{f}: nových relácií {n}")
lines.append(f"Spolu staníc {len(seen_ch)}, relácií {total}")
lines.append("Stanice s programom: " + ", ".join(sorted(seen_ch)))
print("\n".join(lines))
if total == 0:
    open("report.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    sys.exit("Žiadne relácie – guide.xml.gz sa neprepíše")
with gzip.open("guide.xml.gz", "wb") as g:
    g.write(ET.tostring(tv, encoding="utf-8", xml_declaration=True))
open("report.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
