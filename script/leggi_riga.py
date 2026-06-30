"""Rende OGNI riga di f7r in 'pronuncia' latineggiante (espansione completa, non dizionario).
Per giudicare l'assonanza con latino volgare / italiano / francese / tedesco."""
import re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
EVT=r"dati\text16e7.evt.txt"
# chiave caritatevole (come §325)
UNITS=[("qo","qu"),("cth","ct"),("ckh","ch"),("sh","sc"),("ch","c"),("ee","e"),
       ("aiin","ain"),("aiir","air"),("dy","di"),("eey","ei"),("y","i")]
SING={"k":"ch","t":"t","p":"p","f":"f","o":"o","e":"e","a":"a","i":"i","d":"d",
      "l":"l","r":"r","n":"n","s":"s","m":"m","c":"c","h":"h","q":"q","g":"g"}
def expand(w):
    out="";i=0
    while i<len(w):
        for u,v in UNITS:
            if w.startswith(u,i): out+=v;i+=len(u);break
        else: out+=SING.get(w[i],w[i]);i+=1
    return out
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
lines=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H" and m.group(1)=="7r":
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        ws=[w for w in re.sub(r'[^a-z ]','',t).split() if w]
        if ws: lines.append((m.group(2),ws))
for loci,ws in lines:
    raw=" ".join(ws); pron=" ".join(expand(w) for w in ws)
    print(f"\n[{loci}] EVA : {raw}")
    print(f"     LETTA: {pron}")
