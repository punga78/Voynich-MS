# -*- coding: utf-8 -*-
"""Metriche strutturali (entropia, diversita' cluster, run consonantiche) per ceco/croato/rumeno
vs Voynich/latino/polacco. Risponde a 'suona ceco/croato/moldavo del 1400?'."""
import re, sys, math, json, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
EVT=r"dati\text16e7.evt.txt"
def deascii(t):
    t=t.replace("đ","d").replace("Đ","d").replace("ł","l").replace("ß","s")
    t=unicodedata.normalize("NFKD",t)
    return "".join(c for c in t if not unicodedata.combining(c))
def words(txt):
    txt=deascii(re.sub(r'<[^>]+>',' ',txt)).lower().replace('j','i').replace('v','u')
    return [w for w in re.findall(r'[a-z]+',txt) if len(w)>=2]
def wiki(lang):
    j=json.load(open(D+f"\\wiki_{lang}.json",encoding="utf-8"))
    pg=next(iter(j["query"]["pages"].values())); return words(pg.get("extract",""))
VOW=set("aeiouy")
def clusters(w): return re.findall(r'[^aeiouy]{2,}', w)
def H(seq,n):
    c=Counter(tuple(seq[i:i+n]) for i in range(len(seq)-n+1)); tot=sum(c.values())
    return -sum(v/tot*math.log2(v/tot) for v in c.values())
def metrics(ws):
    txt="".join(ws); chars=list(txt)
    vf=sum(1 for ch in chars if ch in VOW)/len(chars)
    cc=[c for w in ws for c in clusters(w)]; runs=[len(c) for c in cc]
    return (100*vf, sum(runs)/len(runs) if runs else 0, max(runs) if runs else 0,
            len(set(cc))/(len(ws)/1000), H(chars,1), H(chars,2)-H(chars,1))
# Voynich grezzo
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
voy=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H":   # tutto il Voynich (trascrittore H), campione grande
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        voy+=[w for w in re.sub(r'[^a-z ]','',t).split() if w]
lat=words(open(D+r"\caesar.xml",encoding="utf-8",errors="ignore").read())
pol=words(open(D+r"\pol.txt",encoding="utf-8",errors="ignore").read())
data=[("Voynich",voy),("Latino",lat),("Polacco",pol),("Ceco",wiki("cs")),("Croato",wiki("hr")),("Rumeno",wiki("ro"))]
N=min(3000,*(len(ws) for _,ws in data))
print(f"(campione livellato a {N} parole per corpus)")
print(f"{'corpus':10} {'%vocali':>8} {'run-med':>8} {'run-max':>8} {'clst/1k':>8} {'H1':>6} {'H2':>6}")
for name,ws in data:
    vf,rm,rx,dv,h1,h2=metrics(ws[:N] if len(ws)>=N else ws)
    print(f"{name:10} {vf:7.1f}% {rm:8.2f} {rx:8d} {dv:8.1f} {h1:6.2f} {h2:6.2f}")
print("\n-> tutte le lingue naturali (slave e romanze) stanno a H2~3.3; il Voynich a ~1.9.")
print("   Nessuna lingua del 1400 puo' avere H2 1.9: il medievale semmai ALZA l'entropia.")
