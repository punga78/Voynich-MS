# -*- coding: utf-8 -*-
"""Test costruttivo (Zandbergen): presentare il METODO DI GENERAZIONE e mostrare che riproduce
le proprieta' del Voynich. Candidato: motore morfologico (prefisso+radice+suffisso da inventari).
Confronto: Voynich reale | Generatore-slot | Latino reale | Latino+cifra a sostituzione.
Proprieta' chiave: entropia condizionale H2 (bassa nel Voynich), struttura parola, langid."""
import re, sys, math, random, unicodedata
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
EVT=r"dati\text16e7.evt.txt"
rng=random.Random(42)
PRE=["qol","qok","qot","qo","lk","ct","sh","ok","ot","ol","or","ar","al","da","so","ch","y","d","s","p","t","k","r","f","l","o"]; PRE.sort(key=len,reverse=True)
SUF=["aiiin","aiin","ain","air","chedy","chey","chy","shedy","shey","eedy","eey","edy","dy","y","ol","al","or","ar","am","s","n","r","m","o"]; SUF.sort(key=len,reverse=True)
def dec(w):
    p=""
    for x in PRE:
        if w.startswith(x) and len(w)>len(x): p=x; break
    rest=w[len(p):]; s=""
    for x in SUF:
        if rest.endswith(x) and len(rest)>len(x): s=x; break
    return p, rest[:len(rest)-len(s)], s
# Voynich reale
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
voy=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H":
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        voy+=[w for w in re.sub(r'[^a-z ]','',t).split() if w]
N=len(voy)
# inventari dal Voynich reale
Pc=Counter(); Rc=Counter(); Sc=Counter()
for w in voy:
    p,r,s=dec(w); Pc[p]+=1; Rc[r]+=1; Sc[s]+=1
def sample(c):
    items,wts=zip(*c.items()); return rng.choices(items,weights=wts)[0]
# GENERATORE: prefisso+radice+suffisso indipendenti
gen=[sample(Pc)+sample(Rc)+sample(Sc) for _ in range(N)]
# Latino reale (stesso numero di 'parole')
def wlat(t):
    t=re.sub(r'<[^>]+>',' ',t).lower().replace('j','i').replace('v','u'); return [w for w in re.findall(r'[a-z]+',t) if len(w)>=1]
lat=wlat(open(D+r"\caesar.xml",encoding="utf-8",errors="ignore").read()+open(D+r"\lat.txt",encoding="utf-8",errors="ignore").read())[:N]
# Latino + cifra a sostituzione 1:1 (alfabeto permutato)
alpha="abcdefghilmnopqrstuvxyz"; perm=list(alpha); rng.shuffle(perm); sub=dict(zip(alpha,perm))
latc=["".join(sub.get(ch,ch) for ch in w) for w in lat]
def H(seq,n):
    c=Counter(seq[i:i+n] for i in range(len(seq)-n+1)); tot=sum(c.values())
    return -sum(v/tot*math.log2(v/tot) for v in c.values())
def H2(words):
    s=" ".join(words); return H(s,2)-H(s,1)
def tt(words): return len(set(words))/len(words)
def mlen(words): return sum(len(w) for w in words)/len(words)
def prof(words,n=3):
    s=" "+" ".join(words)+" "; c=Counter(s[i:i+n] for i in range(len(s)-n+1)); tot=sum(c.values()); return {k:v/tot for k,v in c.items()}
def cos(a,b):
    da=math.sqrt(sum(v*v for v in a.values())); db=math.sqrt(sum(v*v for v in b.values()))
    return sum(a.get(k,0)*b.get(k,0) for k in set(a)|set(b))/(da*db)
# profilo Voynich da meta' A, test su meta' B / generatore / latino
pVoyA=prof(voy[:N//2]); pVoyB=prof(voy[N//2:]); pGen=prof(gen); pLat=prof(lat)
print(f"(campione {N} parole per colonna)\n")
print(f"{'PROPRIETA':24}{'Voynich':>10}{'GENERATORE':>12}{'Latino':>9}{'Lat+cifra':>11}")
print(f"{'H2 entropia condiz.':24}{H2(voy):10.2f}{H2(gen):12.2f}{H2(lat):9.2f}{H2(latc):11.2f}")
print(f"{'lung. media parola':24}{mlen(voy):10.2f}{mlen(gen):12.2f}{mlen(lat):9.2f}{mlen(latc):11.2f}")
print(f"{'type/token':24}{tt(voy):10.2f}{tt(gen):12.2f}{tt(lat):9.2f}{tt(latc):11.2f}")
print(f"\nlangid (cosine al profilo Voynich-meta'A):")
print(f"   Voynich-meta'B (stesso testo)  {cos(pVoyA,pVoyB):.2f}")
print(f"   GENERATORE-slot               {cos(pVoyA,pGen):.2f}   <- riproduce il Voynich?")
print(f"   Latino                        {cos(pVoyA,pLat):.2f}")
print(f"\nparole top generatore: {[w for w,_ in Counter(gen).most_common(5)]}")
print(f"parole top Voynich:    {[w for w,_ in Counter(voy).most_common(5)]}")
print("\n-> Se GENERATORE ~ Voynich su H2/struttura/langid, e Lat+cifra NO (entropia invariata),")
print("   allora il METODO e' generativo (slot), non 'lingua vera + cifrario'. (Zandbergen)")
