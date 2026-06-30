# -*- coding: utf-8 -*-
"""'E' davvero polacco?' Tre prove oggettive sul testo polonizzato:
1) % parole che sono VERE parole polacche (lessico Pan Tadeusz) vs controllo casuale
2) parole-funzione polacche (i, w, z, na, sie, ze, nie, do...) presenti alle giuste frequenze?
3) ripetizione (una lingua non ripete la stessa parola di continuo)"""
import re, sys, random, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
POLF=r"risultati\campioni_3000\voynich_3000_polacco_fonetico.txt"
def deac(t): return "".join(c for c in unicodedata.normalize("NFKD",t) if not unicodedata.combining(c))
def pwords(txt): return [w for w in re.findall(r'[a-z]+',deac(txt.lower())) if len(w)>=1]
polraw=open(D+r"\pol.txt",encoding="utf-8",errors="ignore").read()
POLW=pwords(polraw)
LEX=set(POLW)                       # lessico polacco (forme, de-accentate)
freq=Counter(POLW); tot=len(POLW)
# testo voynich polonizzato (de-accentato per confronto equo)
vw=[deac(w.lower()) for w in open(POLF,encoding="utf-8").read().split() if not w.startswith("#")]
print(f"Lessico polacco (Pan Tadeusz): {len(LEX)} forme, {tot} token")
# 1) parole reali
hit=sum(1 for w in vw if w in LEX)
rng=random.Random(0)
def shuf(w): l=list(w); rng.shuffle(l); return "".join(l)
ctrl=sum(1 for w in vw if shuf(w) in LEX)
print(f"\n1) Parole polacche reali: {100*hit/len(vw):.1f}%  | controllo (lettere mescolate): {100*ctrl/len(vw):.1f}%")
# 2) parole-funzione (le piu' frequenti del polacco)
FUN=["i","w","z","na","sie","ze","nie","do","co","to","a","o","jest","po","za","od","jak","tak"]
print("\n2) parole-funzione: per 1000 parole  [polacco reale -> voynich polonizzato]")
for f in FUN[:10]:
    pr=1000*freq.get(f,0)/tot; vr=1000*sum(1 for w in vw if w==f)/len(vw)
    print(f"   {f:5} {pr:8.1f}  ->  {vr:8.1f}")
# 3) ripetizione
vc=Counter(vw)
print(f"\n3) parola piu' frequente nel voynich polonizzato: {vc.most_common(5)}")
print(f"   token totali {len(vw)}, distinti {len(set(vw))} (type/token {len(set(vw))/len(vw):.2f})")
pc=Counter(POLW)
print(f"   (polacco reale: type/token {len(LEX)/tot:.2f}; parola top {pc.most_common(1)})")
print("\n-> se le parole-funzione mancano e la ripetizione e' anomala, NON e' polacco, per quanto suoni polacco.")
