# -*- coding: utf-8 -*-
"""Test sui numeri primi: il Voynich contiene strutture legate ai primi?

  T1  lunghezze (parole, righe, paragrafi, pagine) che cadono sui primi piu' del previsto
  T2  parole/caratteri in posizione prima diversi dagli altri (cifrario "nullo" a posizioni prime)
  T3  periodicita' a passo primo (chiave o griglia di lunghezza prima)

Ipotesi nulle (p a una coda: "piu' segnale del previsto"):
  - insiemi PSEUDO-PRIMI: i primi vengono rimescolati dentro finestre di 10 interi, quindi stessa
    densita' locale ma nessuna primalita'. L'intero 1 e' escluso (l'inizio riga/paragrafo e' speciale).
  - TRASLAZIONE: per le posizioni nel testo intero, le posizioni prime sono spostate di k; restano
    identici densita' e distanze reciproche.
  - RIMESCOLAMENTO NELLA RIGA (picchi T3): l'ordine delle parole cambia solo dentro la riga (blocchi
    di 9 parole nei corpora). Per i picchi i pseudo-primi non vanno bene: contengono spesso
    proprio il passo cercato, e il test non potrebbe mai risultare significativo.
Correzione di Holm sui test del Voynich. Controlli negativi: latino, polacco, Voynich rimescolato.
Controlli positivi: segnale inserito artificialmente, per misurare la sensibilita'.
Solo libreria standard. Eseguire dalla radice del repository."""
import re, sys, math, random
from collections import Counter
from itertools import chain, compress
from concurrent.futures import ProcessPoolExecutor
import os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
EVT="dati/text16e7.evt.txt"
LAT="dati/corpora_riferimento/caesar.xml"   # non lat.txt: quel file e' una traduzione INGLESE di Cesare
POL="dati/corpora_riferimento/pol.txt"
R=1999          # repliche nulle (p minimo = 1/2000)
RK=499          # repliche nulle per i picchi T3 (testi rimescolati)
RP=199          # repliche nulle nei controlli positivi
SEED=20240
NMAX=400000
sieve=bytearray([1])*(NMAX+1); sieve[0]=sieve[1]=0
for i in range(2,int(NMAX**.5)+1):
    if sieve[i]: sieve[i*i::i]=bytes(len(range(i*i,NMAX+1,i)))

# ---------- dati ----------
loc=re.compile(r'^<(f[^.>]+)\.([^.>]+)\.([^;>]+);H>\s+(.*)')
def carica():
    """Solo testo in paragrafi (unita' P*), trascrittore H. '*' (illeggibile) resta come '?'."""
    righe=[]; par=[]; cur=[]; prec=None
    for l in open(EVT,encoding="latin-1"):
        m=loc.match(l)
        if not m or not m.group(2).startswith("P"): continue
        pag,un,_,t=m.groups(); t=t.strip()
        if cur and (pag,un)!=prec: par.append(cur); cur=[]
        prec=(pag,un); fine=t.endswith("=")
        t=re.sub(r'\{[^}]*\}|[!%]','',t).replace('*','?')
        ws=[w for w in re.sub(r'[^a-z?]',' ',t.lower()).split()]
        if ws: righe.append((pag,ws)); cur.append(ws)
        if fine and cur: par.append(cur); cur=[]
    if cur: par.append(cur)
    return righe,par
def corpus(f):
    t=open(f,encoding="utf-8",errors="replace").read()
    if f.endswith(".xml"): t=re.sub(r'&[^;\s]+;|<[^>]+>',' ',t[t.index("<body"):])
    a=re.search(r'\*\*\* ?START.*',t); b=re.search(r'\*\*\* ?END',t)
    t=t[a.end() if a else 0:b.start() if b else len(t)].lower()
    return re.findall(r'[^\W\d_]+',t)
def glifi(w): return len(re.sub(r'c[tkpf]h|[cs]h|qo|e+|i+[nrlm]?','X',w))

# ---------- nulli e statistiche ----------
def pval(oss,nul): return (1+sum(x>=oss-1e-12 for x in nul))/(1+len(nul))
def pseudo(n,rng):
    m=bytearray(n+1)
    for a in range(2,n+1,10):
        b=list(sieve[a:a+10]); rng.shuffle(b); m[a:a+10]=bytes(b[:n+1-a])
    return m
def riga(nome,oss,nul):
    mu=sum(nul)/len(nul); sd=math.sqrt(sum((x-mu)**2 for x in nul)/len(nul))
    return nome,oss,mu,(oss-mu)/sd if sd else 0.0,pval(oss,nul)

def t1(nome,L,rng,r=R):
    c=Counter(L); n=max(c)
    q=lambda m: sum(v for k,v in c.items() if m[k])/len(L)
    return riga(nome,q(sieve),[q(pseudo(n,rng)) for _ in range(r)])

def chi2(A,T):
    """Chi2 di omogeneita' fra categorie dentro (A) e fuori (T-A) dall'insieme."""
    a=sum(A.values()); n=sum(T.values()); s=0
    if not a or a==n: return 0.0
    for k,t in T.items():
        e=t*a/n; s+=(A[k]-e)**2/(e*(1-a/n))
    return s
def categorie(seq,K=50):
    top={w for w,_ in Counter(seq).most_common(K)}
    return [w if w in top else "#" for w in seq]
def t2_gruppi(nome,gruppi,rng,r=R):
    """Posizione contata da 1 in ogni gruppo (riga, paragrafo, pagina); la prima e' esclusa."""
    cat=iter(categorie([w for g in gruppi for w in g])); pos={}
    for g in gruppi:
        for i in range(1,len(g)+1):
            w=next(cat)
            if i>1: pos.setdefault(i,[]).append(w)
    n=max(pos); P=[pos[i] for i in range(2,n+1)]; T=Counter(chain.from_iterable(P))
    def q(m): return chi2(Counter(chain.from_iterable(compress(P,m[2:n+1]))),T)
    return riga(nome,q(sieve),[q(pseudo(n,rng)) for _ in range(r)])
def Hc(s):
    b=Counter(zip(s,s[1:])); u=Counter(s[:-1]); n=len(s)-1
    return -sum(v/n*math.log2(v/u[a]) for (a,_),v in b.items())
def t2_globale(nome,seq,rng,r=R,entropia=False):
    """Maschera dei primi sull'intero testo contro la stessa maschera traslata (circolare)."""
    n=len(seq); base=bytes(sieve[1:n+1]); T=Counter(seq)
    def q(k):
        s=list(compress(seq,base[-k:]+base[:-k] if k else base))
        return -Hc(s) if entropia else chi2(Counter(s),T)
    return riga(nome,q(0),[q(k) for k in rng.sample(range(1,n),r)])

def eccessi(seq,lo,hi):
    """Coincidenze a distanza d meno la media dei vicini (d+-1, d+-2). Codici in piani di bit: XOR col testo traslato."""
    n=len(seq); cod={c:i for i,c in enumerate(sorted(set(seq)))}; k={}
    X=[cod[c] for c in seq]
    P=[int("".join(["1" if x>>b&1 else "0" for x in X]),2) for b in range(len(cod).bit_length())]
    for d in range(lo-2,hi+3):
        diff=0
        for z in P: diff|=z^(z>>d)
        k[d]=n-d-(diff&((1<<(n-d))-1)).bit_count()
    k={d:v/(n-d) for d,v in k.items()}
    return {d:k[d]-(k[d-2]+k[d-1]+k[d+1]+k[d+2])/4 for d in range(lo,hi+1)}
def picco(e): return 1e4*max(x for d,x in e.items() if sieve[d])
def t3_media(nome,seq,lo,hi,rng):
    e=eccessi(seq,lo,hi)
    med=lambda m:(lambda v:1e4*sum(v)/len(v))([x for d,x in e.items() if m[d]])
    return riga(nome,med(sieve),[med(pseudo(hi,rng)) for _ in range(R)])
def picchi_nulli(righe,car,lo,hi,rng,r):
    out=[]
    for _ in range(r):
        X=[w for l in righe for w in rng.sample(l,len(l))]
        out.append(picco(eccessi("".join(X) if car else X,lo,hi)))
    return out

# ---------- lavori paralleli: ognuno ha un seme proprio, quindi l'esito non dipende dai processi ----------
def dati(quale):
    righe,par=carica(); LR=[ws for _,ws in righe]; W=[w for ws in LR for w in ws]
    if quale=="voy": return LR,W,righe,par
    if quale=="mix": W=W[:]; random.Random(SEED).shuffle(W)
    else: W=corpus({"lat":LAT,"pol":POL}[quale])[:len(W)]
    return [W[i:i+9] for i in range(0,len(W),9)],W,None,None
def lavoro(a):
    tipo,quale,x=a; rng=random.Random(repr((SEED,a))); LR,W,righe,par=dati(quale)
    if tipo=="nulli": return picchi_nulli(LR,x[0],x[1],199,rng,x[2])
    if tipo=="picco": 
        e=eccessi("".join(W) if x[0] else W,x[1],199)
        return picco(e),max((d for d in e if sieve[d]),key=e.get)
    if tipo=="top":
        e=eccessi("".join(W),11,199); return sorted(e,key=e.get,reverse=True)[:8]
    if tipo=="potenza": return potenza(x,W,par,rng)
    C="".join(W)
    if tipo=="test":
        return {0:lambda:t1("T1 lunghezza parole (caratteri)",[len(w) for w in W],rng),
            1:lambda:t2_globale("T2 parole, posizione nel testo",categorie(W),rng),
            2:lambda:t2_globale("T2 caratteri, posizione nel testo",C,rng),
            3:lambda:t2_globale("T2 caratteri estratti, -entropia cond.",C,rng,entropia=True),
            4:lambda:t3_media("T3 parole a distanza 3-199, media",W,3,199,rng),
            5:lambda:t3_media("T3 caratteri a distanza 11-199, media",C,11,199,rng)}[x]()
    PP=[[w for ws in p for w in ws] for p in par]; pag={}
    for p,ws in righe: pag.setdefault(p,[]).extend(ws)
    PG=list(pag.values())
    return [lambda:t1("T1 lunghezza parole (glifi composti)",[glifi(w) for w in W],rng),
       lambda:t1("T1 righe (parole)",[len(v) for v in LR],rng),
       lambda:t1("T1 righe (caratteri)",[sum(map(len,v)) for v in LR],rng),
       lambda:t1("T1 paragrafi (righe)",[len(p) for p in par],rng),
       lambda:t1("T1 paragrafi (parole)",[len(p) for p in PP],rng),
       lambda:t1("T1 pagine (parole)",[len(p) for p in PG],rng),
       lambda:t2_gruppi("T2 parole, posizione nella riga",LR,rng),
       lambda:t2_gruppi("T2 parole, posizione nel paragrafo",PP,rng),
       lambda:t2_gruppi("T2 parole, posizione nella pagina",PG,rng)][x]()

LIV=(0,.01,.02,.05,.10,.15,.20); PROVE=20
CURVE={"T1":"T1 paragrafi allungati a un numero primo di parole",
       "T2":"T2 posizioni prime con parola estranea al contesto",
       "T3":"T3 caratteri copiati da 29 posizioni prima (picco)"}
def potenza(x,W,par,rng):
    """p (T1,T2) o picco (T3) in PROVE testi con una quota f di segnale inserito."""
    quale,f=x; out=[]
    if quale=="T1": Lp=[sum(map(len,p)) for p in par]
    if quale=="T2": tipi=sorted(set(W))
    def pros(v):
        while not sieve[v]: v+=1
        return v
    for _ in range(PROVE):
        if quale=="T1": out.append(t1("",[pros(v) if rng.random()<f else v for v in Lp],rng,RP)[4])
        elif quale=="T2": out.append(t2_globale("",categorie([rng.choice(tipi) if sieve[i+1] and rng.random()<f else w for i,w in enumerate(W)]),rng,RP)[4])
        else:
            X=list("".join(W))
            for i in range(29,len(X)):
                if rng.random()<f: X[i]=X[i-29]
            out.append(picco(eccessi(X,11,199)))
    return out

def holm(P):
    o=sorted(range(len(P)),key=P.__getitem__); out=[0]*len(P); m=0
    for j,i in enumerate(o): m=max(m,min(1,P[i]*(len(P)-j))); out[i]=m
    return out
def stampa(titolo,T):
    print(f"\n== {titolo}\n{'test':42}{'osservato':>11}{'atteso':>11}{'z':>7}{'p':>8}{'p Holm':>8}")
    for (n,o,mu,z,p),h in zip(T,holm([t[4] for t in T])):
        print(f"{n:42}{o:11.4f}{mu:11.4f}{z:7.2f}{p:8.4f}{h:8.3f}{'  <--' if h<.05 else ''}")

def main():
    LR,W,righe,par=dati("voy")
    print(f"Voynich (paragrafi, trascrittore H): {len(W)} parole, {len(LR)} righe, {len(par)} paragrafi, {len({p for p,_ in righe})} pagine")
    PEZZI=4; Q=("voy","mix","lat","pol"); J=[]
    for q in Q:
        J+=[("test",q,i) for i in range(6)]
        for car,lo in ((0,3),(1,11)):
            J.append(("picco",q,(car,lo)))
            J+=[("nulli",q,(car,lo,RK//PEZZI+(i<RK%PEZZI),i)) for i in range(PEZZI)]
    J+=[("strutture","voy",i) for i in range(9)]+[("top","voy",0)]+[("potenza","voy",(c,f)) for c in CURVE for f in LIV]
    with ProcessPoolExecutor(os.cpu_count()) as ex: E=dict(zip(J,ex.map(lavoro,J)))
    def nulli(q,car): return [v for j in J if j[0]=="nulli" and j[1]==q and j[2][0]==car for v in E[j]]
    titoli={"voy":"VOYNICH","mix":"CONTROLLO NEGATIVO: Voynich con parole rimescolate",
            "lat":"CONTROLLO NEGATIVO: latino (Cesare)","pol":"CONTROLLO NEGATIVO: polacco (Pan Tadeusz)"}
    for q in Q:
        T=[E["test",q,i] for i in range(6)]
        T+=[riga("T3 parole, picco max a passo primo",E["picco",q,(0,3)][0],nulli(q,0)),
            riga("T3 caratteri, picco max a passo primo",E["picco",q,(1,11)][0],nulli(q,1))]
        if q=="voy": T+=[E["strutture","voy",i] for i in range(9)]
        stampa(titoli[q],sorted(T,key=lambda t:t[0][:2]))
        print("distanza del picco primo: parole",E["picco",q,(0,3)][1],"| caratteri",E["picco",q,(1,11)][1])
        if q=="voy": print("distanze (caratteri) con piu' coincidenze in eccesso:",
            ", ".join(f"{d}{'*' if sieve[d] else ''}" for d in E["top","voy",0])," (* = primo)")
    print(f"\n== CONTROLLI POSITIVI: quota di {PROVE} prove con p<0.05, per quota di segnale inserito")
    print(f"{'segnale inserito':52}"+"".join(f"{f:>6.0%}" for f in LIV))
    N=nulli("voy",1)
    for c,nome in CURVE.items():
        P=[[pval(v,N) if c=="T3" else v for v in E["potenza","voy",(c,f)]] for f in LIV]
        print(f"{nome:52}"+"".join(f"{sum(p<.05 for p in ps)/PROVE:6.0%}" for ps in P))
if __name__=="__main__": main()
