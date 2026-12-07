# Zoznam staníc (rovnaký ako v aplikácii a na stránke channels.html)
NAMES = [
 "Jednotka","Dvojka","Markíza","JOJ","JOJ Plus","Doma","Dajto","JOJ Krimi","JOJ Cinema","Markíza Klasik","Markíza Krimi",
 "Markíza International","JOJ Family","TA3","RTVS 24","JOJ 24",
 "ČT1","ČT2","Prima","Nova","Prima COOL","Nova Action","Nova Cinema","Nova Krimi","Nova Fun","Nova Lady","Prima MAX","Prima Star",
 "Prima Krimi","Prima Show","Prima Plus","Nova International","Prima Love","TV Barrandov","Kino Barrandov","Barrandov Krimi",
 "Seznam TV","Relax","ČT :D","ČT art","ČT 24","CNN Prima News",
 "HBO","HBO 2","HBO 3","Cinemax","Cinemax 2","Canal+ Action","Filmbox+ One","Filmbox+ Hits","Filmbox+ Emotion","Filmbox+ Comedy",
 "Filmbox+ Love & Crime","Warner TV","Epic Drama","Film+","AMC","AXN","AXN White","AXN Black","Story 4","CS Film","CS Horror",
 "Kanal 1","Film Europe","Film Europe +","Kviff.TV",
]
import re, unicodedata
def norm(s):
    d = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
    d = re.sub(r"\b(hd|fhd|uhd|sd|4k)\b", "", d)
    return re.sub(r"[^a-z0-9+]", "", d)
WANTED = {norm(n) for n in NAMES}
