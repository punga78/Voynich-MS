# -*- coding: utf-8 -*-
"""Scrive in risultati/campioni_3000/ i campioni ESATTI usati nel confronto entropia (§326):
3000 parole/corpus, normalizzate (deascii, lower, j->i, v->u) come date in pasto a H2."""
import re, sys, json, unicodedata, os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
EVT=r"dati\text16e7.evt.txt"
OUT=r"risultati\campioni_3000"
os.makedirs(OUT,exist_ok=True)
def deascii(t):
    t=t.replace("đ","d").replace("Đ","d").replace("ł","l").replace("ß","s")
    return "".join(c for c in unicodedata.normalize("NFKD",t) if not unicodedata.combining(c))
def words(txt):
    txt=deascii(re.sub(r'<[^>]+>',' ',txt)).lower().replace('j','i').replace('v','u')
    return [w for w in re.findall(r'[a-z]+',txt) if len(w)>=2]
def wiki(lang):
    j=json.load(open(D+f"\\wiki_{lang}.json",encoding="utf-8"))
    return words(next(iter(j["query"]["pages"].values())).get("extract",""))
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
voy=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H":
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        voy+=[w for w in re.sub(r'[^a-z ]','',t).split() if w]
lat=words(open(D+r"\caesar.xml",encoding="utf-8",errors="ignore").read())
pol=words(open(D+r"\pol.txt",encoding="utf-8",errors="ignore").read())
data={"voynich":voy,"latino":lat,"polacco":pol,"ceco":wiki("cs"),"croato":wiki("hr"),"rumeno":wiki("ro")}
N=min(3000,*(len(v) for v in data.values()))
for name,ws in data.items():
    s=ws[:N]
    # 12 parole per riga, leggibile
    lines=[" ".join(s[i:i+12]) for i in range(0,len(s),12)]
    open(f"{OUT}\\{name}_3000.txt","w",encoding="utf-8").write("\n".join(lines)+"\n")
    print(f"{name:10} -> {name}_3000.txt ({len(s)} parole)")
readme="""CAMPIONI USATI NEL CONFRONTO ENTROPIA (PROGRESSI.md §326)

Ogni file contiene le prime {N} parole del corpus, NORMALIZZATE esattamente come date in pasto
al calcolo di H2 (entropia condizionale dei caratteri):
- minuscolo; rimozione tag XML/markup
- de-accentazione (NFKD, rimozione diacritici; d-barrato->d, l-barrato->l, ss->s)
- j->i, v->u (uso classico latino, applicato uniformemente)
- solo parole di lettere [a-z], lunghezza >=2
Il Voynich e' in EVA grezzo (trascrittore Takahashi ;H), nessuna chiave applicata.

Fonti: voynich = dati/text16e7.evt.txt ; latino = Cesare (caesar.xml) ;
polacco = Pan Tadeusz (Gutenberg #31536) ; ceco/croato/rumeno = estratti Wikipedia (Evropa/Europa).

Risultato H2: latino 3.48, polacco 3.52, ceco 3.55, croato 3.44, rumeno 3.38 ; VOYNICH 2.32.
""".format(N=N)
open(f"{OUT}\\README.txt","w",encoding="utf-8").write(readme)
print(f"\nScritti in {OUT} ({N} parole/corpus) + README.txt")
