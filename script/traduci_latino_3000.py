# -*- coding: utf-8 -*-
"""'Traduce' (translittera) le 3000 parole Voynich in latino con la chiave delle abbreviazioni
(§325): qo->qu, 9/y->us, dy->dus, ch->c, sh->s, k->c, ... Output in risultati/campioni_3000/."""
import re, sys, os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SRC=r"risultati\campioni_3000\voynich_3000.txt"
DST=r"risultati\campioni_3000\voynich_3000_latino.txt"
# chiave 'abbreviazioni latine' (valore latino dei segni): 9=us, q=qu, gallows=lettere
UNITS=[("qo","qu"),("cth","ct"),("ckh","c"),("sh","s"),("ch","c"),("ee","e"),
       ("aiin","ain"),("aiir","air"),("dy","dus"),("eey","eus"),("y","us")]
SING={"k":"c","t":"t","p":"p","f":"f","o":"o","e":"e","a":"a","i":"i","d":"d",
      "l":"l","r":"r","n":"n","s":"s","m":"m","c":"c","h":"h","q":"q","g":"g"}
def expand(w):
    out="";i=0
    while i<len(w):
        for u,v in UNITS:
            if w.startswith(u,i): out+=v;i+=len(u);break
        else: out+=SING.get(w[i],w[i]);i+=1
    return out
words=open(SRC,encoding="utf-8").read().split()
lat=[expand(w) for w in words]
lines=[" ".join(lat[i:i+12]) for i in range(0,len(lat),12)]
hdr=("# VOYNICH 3000 PAROLE 'TRADOTTO' IN LATINO (translitterazione meccanica, chiave §325)\n"
     "# qo->qu  y(9)->us  dy->dus  ch->c  sh->s  k->c  cth->ct  ckh->c  ee->e  aiin->ain\n"
     "# NB: e' una translitterazione delle FORME, non una traduzione di senso. Vedi §325/§326:\n"
     "#     produce latino-forma ma non latino reale (entropia 2.32, fonotattica 72%% legale).\n\n")
open(DST,"w",encoding="utf-8").write(hdr+"\n".join(lines)+"\n")
print(f"Scritto {DST}\n{len(words)} parole tradotte.\nAnteprima (prime 36):")
print(" ".join(lat[:36]))
