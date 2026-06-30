# -*- coding: utf-8 -*-
"""'Polonizza' la grafia del Voynich: rende i glifi in ortografia POLACCA cosi' un TTS polacco
(Google Translate / ttsmp3 / Edge) lo pronuncia con suoni slavi autentici.
sh->sz, ch->cz, cth->szcz, ckh->szk, qo->kw, q->k, y->y, aiin->ajn."""
import re, sys, os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SRC=r"risultati\campioni_3000\voynich_3000.txt"
DST=r"risultati\campioni_3000\voynich_3000_polacco_fonetico.txt"
UNITS=[("aiin","ajn"),("aiir","ajr"),("aiil","ajl"),("cth","szcz"),("ckh","szk"),
       ("iin","in"),("qo","kw"),("sh","sz"),("ch","cz"),("ee","e")]
SING={"q":"k","k":"k","t":"t","p":"p","f":"f","o":"o","e":"e","a":"a","i":"i","y":"y",
      "d":"d","l":"l","r":"r","n":"n","s":"s","m":"m","c":"c","h":"h","g":"g"}
def pol(w):
    out="";i=0
    while i<len(w):
        for u,v in UNITS:
            if w.startswith(u,i): out+=v;i+=len(u);break
        else: out+=SING.get(w[i],w[i]);i+=1
    return out
words=[w for w in open(SRC,encoding="utf-8").read().split() if not w.startswith("#")]
pl=[pol(w) for w in words]
lines=[" ".join(pl[i:i+12]) for i in range(0,len(pl),12)]
hdr=("# VOYNICH in ORTOGRAFIA POLACCA - incolla in un TTS polacco (translate.google.com,\n"
     "# ttsmp3.com, Edge 'Leggi ad alta voce') per sentire la pronuncia slava.\n"
     "# sh->sz  ch->cz  cth->szcz  ckh->szk  qo->kw  q->k  aiin->ajn  y->y\n\n")
open(DST,"w",encoding="utf-8").write(hdr+"\n".join(lines)+"\n")
print("Scritto:",DST)
print("\nAnteprima (prime 40 parole) da incollare nel TTS polacco:\n")
print(" ".join(pl[:40]))
