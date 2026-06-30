"""Controllo: il 29% di 'parole latine' e' segnale o coincidenza? Confronto con lettere
mescolate e con stringhe casuali (stesse lunghezze)."""
import re, sys, random
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
EVT=r"dati\text16e7.evt.txt"
PLINY=r"dati\corpora_riferimento\pliny.xml"
txt=re.sub(r'<[^>]+>',' ',open(PLINY,encoding='utf-8',errors='ignore').read()).lower().replace('j','i').replace('v','u')
LAT=set(w for w in re.findall(r'[a-z]+',txt) if len(w)>=2)
UNITS=[("qo","qu"),("cth","ct"),("ckh","c"),("sh","s"),("ch","c"),("ee","e"),("aiin","ain"),("aiir","air"),("dy","dus"),("eey","eus"),("y","us")]
SING={"k":"c","t":"t","p":"p","f":"f","o":"o","e":"e","a":"a","i":"i","d":"d","l":"l","r":"r","n":"n","s":"s","m":"m","c":"c","h":"h","q":"q","g":"g"}
def expand(w):
    out="";i=0
    while i<len(w):
        for u,v in UNITS:
            if w.startswith(u,i): out+=v;i+=len(u);break
        else: out+=SING.get(w[i],w[i]);i+=1
    return out
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
W=[]; ALL=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H":
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        ws=[w for w in re.sub(r'[^a-z ]','',t).split() if w]; ALL+=ws
        if m.group(1)=="7r": W+=ws
def rate(words): return 100*sum(1 for w in words if expand(w) in LAT)/len(words)
real=rate(W)
chars=[c for w in ALL for c in w]; freq=Counter(chars); pool=list(freq.elements())
rng=random.Random(1)
def shuffled():
    out=[]
    for w in W:
        l=list(w); rng.shuffle(l); out.append("".join(l))
    return rate(out)
def randoms():
    out=[]
    for w in W: out.append("".join(rng.choice(pool) for _ in range(len(w))))
    return rate(out)
sh=sum(shuffled() for _ in range(8))/8
rd=sum(randoms() for _ in range(8))/8
print(f"f7r REALE -> latino:                 {real:.1f}%")
print(f"CONTROLLO lettere mescolate (x8):     {sh:.1f}%")
print(f"CONTROLLO stringhe casuali EVA (x8):  {rd:.1f}%")
# distribuzione per lunghezza dei 'successi'
hits=[expand(w) for w in W if expand(w) in LAT]
print(f"\nparole 'latine' trovate: {hits}")
print(f"lunghezza media dei successi: {sum(len(h) for h in hits)/len(hits):.1f} caratteri (frammenti corti)")
print(f"successi distinti: {len(set(hits))} su {len(hits)} (ripetuti -> impossibile in latino reale)")
print("\n-> se REALE ~ CONTROLLI, il 29% e' COINCIDENZA (lessico enorme + frammenti corti), non latino.")
