# -*- coding: utf-8 -*-
"""Controlli a sostegno (o a smentita) delle affermazioni della bozza e del post:
  1 quali sezioni del manoscritto sono usate      4 H2 con e senza spazi
  2 generatore addestrato e valutato su parti     5 coseno stessa lingua (meta' contro meta')
    DIVERSE, contro la semplice ripesca di parole 6 quota di parole funzionali
  3 H2 del latino con cifrari 1:1, omofonico e verboso
Solo libreria standard. Eseguire dalla radice del repository."""
import re, sys, math, json, random, unicodedata
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
EVT="dati/text16e7.evt.txt"; D="dati/corpora_riferimento/"
SEMI=range(1,6)   # i valori del generatore sono medie su 5 semi
# stesse liste di generatore_v2.py
PRE=["qol","qok","qot","qo","lk","ct","sh","ok","ot","ol","or","ar","al","da","so","ch","y","d","s","p","t","k","r","f","l","o"]; PRE.sort(key=len,reverse=True)
SUF=["aiiin","aiin","ain","air","chedy","chey","chy","shedy","shey","eedy","eey","edy","dy","y","ol","al","or","ar","am","s","n","r","m","o"]; SUF.sort(key=len,reverse=True)
def dec(w):
    p=next((x for x in PRE if w.startswith(x) and len(w)>len(x)),""); r=w[len(p):]
    s=next((x for x in SUF if r.endswith(x) and len(r)>len(x)),"")
    return p, r[:len(r)-len(s)], s
def H(s,n):
    c=Counter(s[i:i+n] for i in range(len(s)-n+1)); t=sum(c.values())
    return -sum(v/t*math.log2(v/t) for v in c.values())
def H2(ws,sp=" "): s=sp.join(ws); return H(s,2)-H(s,1)
def prof(ws):
    s=" "+" ".join(ws)+" "; c=Counter(s[i:i+3] for i in range(len(s)-2)); t=sum(c.values())
    return {k:v/t for k,v in c.items()}
def cos(a,b):
    n=lambda x:math.sqrt(sum(v*v for v in x.values()))
    return sum(v*b.get(k,0) for k,v in a.items())/(n(a)*n(b))
def genera(ws,k,seme):
    rng=random.Random(seme); R=Counter(); P=defaultdict(Counter); S=defaultdict(Counter)
    for w in ws: p,r,s=dec(w); R[r]+=1; P[r][p]+=1; S[r][s]+=1
    e=lambda c:rng.choices(list(c),list(c.values()))[0]
    return [e(P[r])+r+e(S[r]) for r in rng.choices(list(R),list(R.values()),k=k)]
def ripesca(ws,k,seme): return random.Random(seme).choices(ws,k=k)
def media(f): v=[f(s) for s in SEMI]; return sum(v)/len(v)
def leggi(f): return open(D+f,encoding="utf-8",errors="ignore").read()
def parole(t):
    t="".join(c for c in unicodedata.normalize("NFKD",t.replace("ł","l").replace("đ","d")) if not unicodedata.combining(c))
    return re.findall(r'[a-z]+',re.sub(r'<[^>]+>',' ',t).lower())

voy=[]; sez=Counter(); tag={}
NOMI={"H":"erbario","S":"ricette/stelle","B":"balneologica","C":"cosmologica","P":"farmaceutica","T":"solo testo","Z":"zodiaco","A":"astronomica"}
loc=re.compile(r'^<(f[A-Za-z0-9]+)\.[A-Za-z0-9]+\.\d+;H>\s+(.*)')
for l in open(EVT,encoding="ascii",errors="ignore"):
    m=re.match(r'^## <(f\w+)>\s+\{.*\$I=(\w)',l)
    if m: tag[m[1]]=m[2]
    m=loc.match(l.strip())
    if m:
        ws=re.sub(r'[^a-z ]','',re.sub(r'[,.=-]',' ',re.sub(r'\{[^}]*\}|[!*]','',m[2]))).split()
        voy+=ws; sez[tag.get(m[1],"?")]+=len(ws)
N=len(voy); h=N//2; A,B=voy[:h],voy[h:]
print(f"== 1. Testo usato: {N} parole, tutto il manoscritto")
for k,v in sez.most_common(): print(f"   {NOMI.get(k,k):16}{v:7}  {100*v/N:4.1f}%")

print("\n== 2. Generatore a slot dipendenti (medie su 5 semi)")
print(f"   ingredienti: {len({dec(w)[1] for w in voy})} radici distinte, {len({dec(w)[:2] for w in voy})} coppie prefisso-radice, {len({dec(w)[1:] for w in voy})} radice-suffisso; {len(set(voy))} tipi di parola reali")
V=set(voy); vic=lambda w:100*sum(w[i] in w[max(0,i-10):i] for i in range(N))/N
PA,PB=prof(A),prof(B)
print(f"   {'':44}{'reale':>8}{'slot':>8}{'ripesca':>9}")
def r(n,x,f,d=3): print(f"   {n:44}{x:8.{d}f}{media(lambda s:f(genera,s)):8.{d}f}{media(lambda s:f(ripesca,s)):9.{d}f}")
r("H2 (addestrato su tutto)",H2(voy),lambda g,s:H2(g(voy,N,s)))
r("H2 (addestrato su 1a meta'; reale = 2a meta')",H2(B),lambda g,s:H2(g(A,h,s)))
r("coseno con 1a meta', addestrato su 1a",1.0,lambda g,s:cos(prof(g(A,h,s)),PA))
r("coseno con 2a meta', addestrato su 1a",cos(PA,PB),lambda g,s:cos(prof(g(A,h,s)),PB))
r("% parole gia' presenti nel manoscritto",100.0,lambda g,s:100*sum(w in V for w in g(voy,N,s))/N,1)
r("% parole ripetute entro le 10 precedenti",vic(voy),lambda g,s:vic(g(voy,N,s)),1)
print("   ('ripesca' = parole reali estratte a caso con ripetizione, senza alcun modello)")

print("\n== 3. Latino (Cesare) cifrato: H2 e lunghezza media")
lat=[w.replace('j','i').replace('v','u') for w in re.findall(r'[a-z]+',re.sub(r'<[^>]+>',' ',leggi("caesar.xml")).lower())][:N]
rng=random.Random(5); al=sorted(set("".join(lat))); f=Counter("".join(lat)); T=sum(f.values())
pm=al[:]; rng.shuffle(pm); uno=dict(zip(al,pm)); k=iter(range(0x4e00,0x5000))
om={c:[chr(next(k)) for _ in range(max(1,round(60*f[c]/T)))] for c in al}
dg=[a+b for a in "oqyda" for b in "ktlrn"]; rng.shuffle(dg); ve=dict(zip(al,dg))
for n,ws in (("latino in chiaro",lat),("sostituzione 1:1",["".join(uno[c] for c in w) for w in lat]),
             (f"omofonico ({sum(map(len,om.values()))} segni)",["".join(rng.choice(om[c]) for c in w) for w in lat]),
             ("verboso (1 lettera -> 2 segni fissi)",["".join(ve[c] for c in w) for w in lat]),("Voynich",voy)):
    print(f"   {n:40}{H2(ws):6.2f}{sum(map(len,ws))/N:7.1f}")

print("\n== 4. H2 secondo la definizione")
for n,ws in (("Voynich",voy),("Latino",lat)):
    print(f"   {n:9} tutto: con spazi {H2(ws):.2f}, senza {H2(ws,''):.2f} | 3000 parole: con spazi {H2(ws[:3000]):.2f}, senza {H2(ws[:3000],''):.2f}")

print("\n== 5. Coseno trigrammi, prima contro seconda meta' dello stesso corpus")
wiki=lambda l:parole(next(iter(json.loads(leggi(f"wiki_{l}.json"))["query"]["pages"].values()))["extract"])
for n,ws in (("Voynich",voy),("Latino",parole(leggi("caesar.xml"))),("Polacco",parole(leggi("pol.txt"))),("Ceco",wiki("cs")),("Croato",wiki("hr")),("Rumeno",wiki("ro"))):
    print(f"   {n:9}{cos(prof(ws[:len(ws)//2]),prof(ws[len(ws)//2:])):6.3f}  ({len(ws)} parole)")

print("\n== 6. Parole funzionali (% delle parole)")
c=Counter(lat); print(f"   latino et+in+est: {100*sum(c[w] for w in ('et','in','est'))/N:.1f}")
c=Counter(re.findall(r'[^\W\d_]+',leggi("pol.txt").lower())); t=sum(c.values())
print(f"   polacco i+w+z+sie: {100*sum(c[w] for w in ('i','w','z','się','siê'))/t:.1f}")
print("   Voynich, le piu' frequenti: "+", ".join(f"{w} {100*v/N:.1f}" for w,v in Counter(voy).most_common(5)))
