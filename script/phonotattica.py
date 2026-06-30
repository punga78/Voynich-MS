"""Test fonotattico: la riga f7r 'letta in latino' rispetta la fonotattica del latino reale?
Confronto coi gruppi consonantici (cluster) attestati in latino (Cesare+Vulgata+lat.txt).
Baseline: latino vero (Cesare) e Voynich grezzo."""
import re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
EVT=r"dati\text16e7.evt.txt"
VOW=set("aeiou")
def words(txt):
    txt=re.sub(r'<[^>]+>',' ',txt).lower().replace('j','i').replace('v','u').replace('y','i')
    return [w for w in re.findall(r'[a-z]+',txt) if len(w)>=2]
def clusters(w):  # gruppi = run massimali di consonanti
    return re.findall(r'[^aeiou]{2,}', w)
# latino di riferimento
lat=[]
for fn in ("lat.txt","caesar.xml","lat_vulgate.txt"):
    lat+=words(open(D+"\\"+fn,encoding="utf-8",errors="ignore").read())
LATCC=set(c for w in lat for c in clusters(w))
print(f"Latino: {len(lat)} parole, {len(LATCC)} cluster consonantici attestati")
# espansione f7r (come §325/leggi_riga)
UNITS=[("qo","qu"),("cth","ct"),("ckh","ch"),("sh","sc"),("ch","c"),("ee","e"),("aiin","ain"),("aiir","air"),("dy","di"),("eey","ei"),("y","i")]
SING={"k":"ch","t":"t","p":"p","f":"f","o":"o","e":"e","a":"a","i":"i","d":"d","l":"l","r":"r","n":"n","s":"s","m":"m","c":"c","h":"h","q":"q","g":"g"}
def expand(w):
    out="";i=0
    while i<len(w):
        for u,v in UNITS:
            if w.startswith(u,i): out+=v;i+=len(u);break
        else: out+=SING.get(w[i],w[i]);i+=1
    return out
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
voy=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H" and m.group(1)=="7r":
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        voy+=[w for w in re.sub(r'[^a-z ]','',t).split() if w]
exp=[expand(w) for w in voy]
def legal_pct(ws):
    tot=ill=0; bad=Counter()
    for w in ws:
        for c in clusters(w):
            tot+=1
            if c not in LATCC: ill+=1; bad[c]+=1
    return (100*(tot-ill)/tot if tot else 100), tot, bad
import random
caes=words(open(D+"\\caesar.xml",encoding="utf-8",errors="ignore").read())
samp=random.Random(0).sample(caes,len(exp))
for name,ws in [("LATINO vero (Cesare)",samp),("f7r ESPANSA in latino",exp),("Voynich GREZZO",voy)]:
    pct,tot,bad=legal_pct(ws)
    print(f"\n{name}: cluster legali in latino = {pct:.1f}%  (su {tot} cluster)")
    if bad: print(f"   cluster ILLEGALI piu' frequenti: {dict(bad.most_common(10))}")
print("\n-> latino vero ~100%. Se l'espansione e' molto sotto, NON e' fonotatticamente latino")
print("   (ne' romanzo/germanico: qch-,scch-,cph- illegali ovunque).")
