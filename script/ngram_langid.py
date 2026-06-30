# -*- coding: utf-8 -*-
"""Language-ID statistico (trigrammi di caratteri, come fastText/langdetect) NON circolare.
Profilo per lingua, poi classifica il Voynich (grezzo e translitterato). Domanda chiave:
il Voynich e' VICINO a una lingua, o OUTLIER lontano da tutte? Confronto con le distanze
lingua-lingua reali."""
import re, sys, json, unicodedata, math
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
EVT=r"dati\text16e7.evt.txt"
LATF=r"risultati\campioni_3000\voynich_3000_latino.txt"
def norm(t):
    t=t.replace("đ","d").replace("ł","l").replace("ß","s")
    t=unicodedata.normalize("NFKD",t); t="".join(c for c in t if not unicodedata.combining(c))
    t=re.sub(r'<[^>]+>',' ',t).lower(); t=re.sub(r'[^a-z]+',' ',t)
    return re.sub(r'\s+',' ',t).strip()
def prof(text,n=3):
    s=" "+text+" "; c=Counter(s[i:i+n] for i in range(len(s)-n+1) if ' ' not in s[i+1:i+n-1] or True)
    tot=sum(c.values()); return {k:v/tot for k,v in c.items()}
def cos(a,b):
    keys=set(a)|set(b); import math
    da=math.sqrt(sum(v*v for v in a.values())); db=math.sqrt(sum(v*v for v in b.values()))
    return sum(a.get(k,0)*b.get(k,0) for k in keys)/(da*db)
def loadwiki(l):
    j=json.load(open(D+f"\\wiki_{l}.json",encoding="utf-8")); return next(iter(j["query"]["pages"].values())).get("extract","")
CORP={
 "Latino":  open(D+r"\caesar.xml",encoding="utf-8",errors="ignore").read()+open(D+r"\lat.txt",encoding="utf-8",errors="ignore").read(),
 "Polacco": open(D+r"\pol.txt",encoding="utf-8",errors="ignore").read(),
 "Ceco":    loadwiki("cs"), "Croato": loadwiki("hr"), "Rumeno": loadwiki("ro"),
 "Inglese": open(D+r"\bible_en.txt",encoding="utf-8",errors="ignore").read(),
}
P={k:prof(norm(v)[:300000]) for k,v in CORP.items()}
# Voynich grezzo
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
voy=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H":
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        voy.append(re.sub(r'[^a-z ]','',t))
voytxt=norm(" ".join(voy)); Pvoy=prof(voytxt)
latf=" ".join(w for w in open(LATF,encoding="utf-8").read().split() if not w.startswith("#"))
Platf=prof(norm(latf))
print("== Quanto sono simili le lingue VERE tra loro (baseline)? cosine trigrammi")
langs=list(P)
sims=[(cos(P[a],P[b]),a,b) for i,a in enumerate(langs) for b in langs[i+1:]]
print(f"   range lingua-lingua: {min(s for s,_,_ in sims):.2f} - {max(s for s,_,_ in sims):.2f} (media {sum(s for s,_,_ in sims)/len(sims):.2f})")
print(f"   piu' vicine: {max(sims)[1]}~{max(sims)[2]} = {max(sims)[0]:.2f}")
print("\n== VOYNICH GREZZO: similarita' a ciascuna lingua")
for s,l in sorted(((cos(Pvoy,P[l]),l) for l in P),reverse=True):
    print(f"   {l:9} {s:.2f}")
print("\n== VOYNICH 'translitterato in latino' (chiave mia): similarita'")
for s,l in sorted(((cos(Platf,P[l]),l) for l in P),reverse=True):
    print(f"   {l:9} {s:.2f}")
print("\n-> se il Voynich-grezzo e' molto sotto il range lingua-lingua, e' OUTLIER (nessuna lingua).")
print("   Se il translitterato 'salta' verso il latino, e' la mia chiave a crearlo, non il testo.")
