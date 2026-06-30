"""
Test 'sostituzione/espansione con lettere latine'. Chiave CARITATEVOLE basata sulle forme
delle abbreviazioni (qo->qu, 9/y->us, ch->c, dy->dus, gallows->t/c/p/f...). Espando le parole
reali di f7r e verifico quante sono VERE parole latine (corpus Plinio). Sanity check sul lessico.
"""
import re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
EVT=r"dati\text16e7.evt.txt"
PLINY=r"dati\corpora_riferimento\pliny.xml"

# lessico latino reale
txt=re.sub(r'<[^>]+>',' ',open(PLINY,encoding='utf-8',errors='ignore').read()).lower()
txt=txt.replace('j','i').replace('v','u')
LAT=set(w for w in re.findall(r'[a-z]+',txt) if len(w)>=2)
print(f"Lessico latino (Plinio): {len(LAT)} parole distinte")
for w in ['herba','aqua','radix','folium','semen','est','et','aut','flos','succus']:
    print(f"  sanity: '{w}' in latino? {w.replace('v','u') in LAT}")

# chiave caritatevole glifo->latino (unita' multi-char + singoli)
UNITS=[("qo","qu"),("cth","ct"),("ckh","c"),("sh","s"),("ch","c"),("ee","e"),
       ("aiin","ain"),("aiir","air"),("dy","dus"),("eey","eus"),("y","us")]
SING={"k":"c","t":"t","p":"p","f":"f","o":"o","e":"e","a":"a","i":"i","d":"d",
      "l":"l","r":"r","n":"n","s":"s","m":"m","c":"c","h":"h","q":"q","g":"g"}
def expand(w):
    out=""; i=0
    while i<len(w):
        for u,v in UNITS:
            if w.startswith(u,i): out+=v; i+=len(u); break
        else:
            out+=SING.get(w[i],w[i]); i+=1
    return out

# parole di f7r
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
W=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H" and m.group(1)=="7r":
        t=m.group(5); t=re.sub(r'\{[^}]*\}','',t); t=re.sub(r'[!*]','',t); t=re.sub(r'[,.=-]',' ',t)
        W+=[w for w in re.sub(r'[^a-z ]','',t).split() if w]

print(f"\nf7r: {len(W)} parole. Espansione (parola Voynich -> 'latino'):")
hit=0
for w in W[:20]:
    e=expand(w); islat=e in LAT
    hit+= (e in LAT)
    print(f"  {w:10} -> {e:12} {'<-- LATINO!' if islat else ''}")
tot=sum(1 for w in W if expand(w) in LAT)
print(f"\nSU TUTTE le {len(W)} parole di f7r: {tot} ({100*tot/len(W):.1f}%) diventano vere parole latine")
# baseline: parole Voynich grezze gia' latine?
raw=sum(1 for w in W if w in LAT)
print(f"  (baseline parole Voynich grezze gia' in latino: {raw})")
print("\n-> se ~0% diventa latino, la sostituzione/espansione NON produce latino: forme prese in")
print("   prestito, ma sotto non c'e' latino (coerente §314/§325).")
