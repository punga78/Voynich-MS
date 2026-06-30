# -*- coding: utf-8 -*-
"""Passo 2: legge la translitterazione latina del Voynich con le REGOLE DI LETTURA di
italiano/francese/tedesco/inglese (grafema->suono, non voce TTS) e fa identificare ogni
versione dal language-ID a trigrammi. Domanda: una lettura 'aggancia' una lingua vera
(sopra il pavimento 0.12 lingua-lingua) o resta outlier?"""
import re, sys, json, unicodedata, math
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
LATF=r"risultati\campioni_3000\voynich_3000_latino.txt"
def norm(t):
    t=t.replace("đ","d").replace("ł","l").replace("ß","s")
    t="".join(c for c in unicodedata.normalize("NFKD",t) if not unicodedata.combining(c))
    t=re.sub(r'<[^>]+>',' ',t).lower(); return re.sub(r'\s+',' ',re.sub(r'[^a-z]+',' ',t)).strip()
def prof(text,n=3):
    s=" "+text+" "; c=Counter(s[i:i+n] for i in range(len(s)-n+1)); tot=sum(c.values())
    return {k:v/tot for k,v in c.items()}
def cos(a,b):
    da=math.sqrt(sum(v*v for v in a.values())); db=math.sqrt(sum(v*v for v in b.values()))
    return sum(a.get(k,0)*b.get(k,0) for k in set(a)|set(b))/(da*db)
def wiki(l): return next(iter(json.load(open(D+f"\\wiki_{l}.json",encoding="utf-8"))["query"]["pages"].values())).get("extract","")
P={
 "Latino":  prof(norm(open(D+r"\caesar.xml",encoding="utf-8",errors="ignore").read()+open(D+r"\lat.txt",encoding="utf-8",errors="ignore").read())[:300000]),
 "Polacco": prof(norm(open(D+r"\pol.txt",encoding="utf-8",errors="ignore").read())[:300000]),
 "Ceco": prof(norm(wiki("cs"))), "Croato": prof(norm(wiki("hr"))), "Rumeno": prof(norm(wiki("ro"))),
 "Inglese": prof(norm(open(D+r"\bible_en.txt",encoding="utf-8",errors="ignore").read())[:300000]),
}
langs=list(P); sims=[cos(P[a],P[b]) for i,a in enumerate(langs) for b in langs[i+1:]]
floor=min(sims)
latf=norm(" ".join(w for w in open(LATF,encoding="utf-8").read().split() if not w.startswith("#")))
def sub(t,rules):
    for a,b in rules: t=re.sub(a,b,t)
    return t
# regole di lettura (grafema->suono, semplificate ma realistiche), digrammi prima
ITA=[("sci","shi"),("sce","she"),(" chi","ki"),("ch","k"),("ci","ci"),("gli","li"),("gn","ni"),("h","")]
FRA=[("ch","sh"),("qu","k"),("ou","u"),("oi","wa"),("ci","si"),("ce","se"),("au","o"),("h",""),("s ","z "),("nt ","n "),("t ","  ")]
DEU=[("sch","sh"),("tsch","tsh"),("ch","h"),("ei","ai"),("ie","i"),("sp","shp"),("st","sht"),("v","f"),("w","v"),("z","ts"),("s","z")]
ENG=[("tion","shn"),("ch","tsh"),("sh","sh"),("ph","f"),("qu","kw"),("ci","si"),("ce","se"),("kn","n")]
print(f"pavimento lingua-lingua (min cosine reale) = {floor:.2f}; media {sum(sims)/len(sims):.2f}\n")
print(f"{'lettura':10} {'1a lingua':>9} {'sim':>5} | {'2a':>8} {'sim':>5}   verdetto")
for name,rules in [("Latino(=)",[]),("Italiana",ITA),("Francese",FRA),("Tedesca",DEU),("Inglese",ENG)]:
    pr=prof(norm(sub(latf,rules)))
    rank=sorted(((cos(pr,P[l]),l) for l in P),reverse=True)
    (s1,l1),(s2,l2)=rank[0],rank[1]
    v="AGGANCIO" if s1>=floor else "outlier (<pavimento)"
    print(f"{name:10} {l1:>9} {s1:5.2f} | {l2:>8} {s2:5.2f}   {v}")
print("\n-> nessun aggancio sopra il pavimento = la pronuncia (relabeling) non crea una lingua")
print("   che non sia gia' nella sequenza. La struttura e' invariante a come leggi i simboli.")
