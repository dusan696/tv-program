# Z veľkých zoznamov staníc vyberie len tie naše a uloží ich do priečinka work/
import os, re, sys
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(__file__))
from names import WANTED, norm

SOURCES = {"a": "m.tv.sms.cz", "b": "mujtvprogram.cz", "c": "webtv.sk"}
os.makedirs("work", exist_ok=True)
report = []
for key, site in SOURCES.items():
    src = f"epg/sites/{site}/{site}.channels.xml"
    if not os.path.exists(src):
        report.append(f"{site}: zoznam staníc sa nenašiel"); ET.ElementTree(ET.Element("channels")).write(f"work/{key}.channels.xml"); continue
    root = ET.parse(src).getroot()
    out = ET.Element("channels")
    seen = set()
    for ch in root.iter("channel"):
        n = norm(ch.text or "")
        if n in WANTED and n not in seen:
            seen.add(n); out.append(ch)
    ET.ElementTree(out).write(f"work/{key}.channels.xml", encoding="utf-8", xml_declaration=True)
    report.append(f"{site}: vybraných staníc {len(seen)}")
open("work/filter_report.txt", "w", encoding="utf-8").write("\n".join(report))
print("\n".join(report))
