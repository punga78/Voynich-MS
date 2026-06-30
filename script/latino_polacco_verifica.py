# -*- coding: utf-8 -*-
"""Testa l'ipotesi 'latino polacchizzato' sul file voynich_3000_latino.txt:
le parole translitterate cadono su parole VERE (latine o polacche)? E le PAROLE-FUNZIONE,
che in ogni lingua sono ~30-50%% dei token, ci sono? Senza parole-funzione non e' lingua."""
import re, sys, random, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
LATF=r"risultati\campioni_3000\voynich_3000_latino.txt"
def deac(t): return "".join(c for c in unicodedata.normalize("NFKD",t) if not unicodedata.combining(c))
def w_lat(txt):
    txt=re.sub(r'<[^>]+>',' ',txt).lower().replace('j','i').replace('v','u')
    return [w for w in re.findall(r'[a-z]+',txt) if len(w)>=1]
def w_pol(txt): return [w for w in re.findall(r'[a-z]+',deac(txt.lower())) if len(w)>=1]
LAT=w_lat(open(D+r"\pliny.xml",encoding="utf-8",errors="ignore").read())+w_lat(open(D+r"\caesar.xml",encoding="utf-8",errors="ignore").read())
POL=w_pol(open(D+r"\pol.txt",encoding="utf-8",errors="ignore").read())
LEXl,LEXp=set(LAT),set(POL); fl,fp=Counter(LAT),Counter(POL); tl,tp=len(LAT),len(POL)
vw=[w.lower() for w in open(LATF,encoding="utf-8").read().split() if not w.startswith("#")]
rng=random.Random(0)
def shuf(w): l=list(w); rng.shuffle(l); return "".join(l)
print(f"voynich 'latino': {len(vw)} parole\n")
for name,LEX in [("LATINO",LEXl),("POLACCO",LEXp)]:
    h=100*sum(1 for w in vw if w in LEX)/len(vw)
    c=100*sum(1 for w in vw if shuf(w) in LEX)/len(vw)
    print(f"parole reali in {name}: {h:.1f}%  | controllo casuale: {c:.1f}%  (segnale = {h-c:+.1f})")
FUNl=["et","in","est","ad","ut","non","cum","qui","quae","quod","de","ex","per","sed","autem","enim"]
FUNp=["i","w","z","na","sie","ze","nie","do","co","to","a","o","po","za","od","jest"]
def funrate(words,fun,fr,tot):
    print(f"\nparole-funzione  [reale/1000 -> voynich/1000]")
    miss=0
    for f in fun:
        rr=1000*fr.get(f,0)/tot; vr=1000*sum(1 for w in words if w==f)/len(words)
        if vr==0: miss+=1
        print(f"   {f:6} {rr:7.1f} -> {vr:6.1f}")
    print(f"   ASSENTI nel voynich: {miss}/{len(fun)}")
print("\n== LATINO =="); funrate(vw,FUNl,fl,tl)
print("\n== POLACCO =="); funrate(vw,FUNp,fp,tp)
vc=Counter(vw)
print(f"\nparola piu' frequente nel voynich: {vc.most_common(4)}")
print(f"(latino reale top: {fl.most_common(3)} ; polacco reale top: {fp.most_common(3)})")
print("\n-> nelle lingue la parola top e' una PAROLA-FUNZIONE (et / w). Se nel voynich e' una")
print("   parola-contenuto ripetuta e le funzioni mancano, non e' ne' latino ne' polacco.")
