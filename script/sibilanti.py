# -*- coding: utf-8 -*-
"""'Suono slavo?' Test della densita' di SIBILANTI PALATALI (sh/ch-like), il tratto che da'
alle lingue slave la loro 'assonanza'. Voynich (sh/ch) vs slave (s/c/z con caron, sz/cz/rz)
vs romanze/latino. Per 100 caratteri e % parole che ne contengono."""
import re, sys, json
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D=r"dati\corpora_riferimento"
EVT=r"dati\text16e7.evt.txt"
def raw(txt): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',txt)).lower()
def wiki(lang):
    j=json.load(open(D+f"\\wiki_{lang}.json",encoding="utf-8"))
    return raw(next(iter(j["query"]["pages"].values())).get("extract",""))
# Voynich EVA: parole
loc=re.compile(r'^<f([A-Za-z0-9]+)\.([A-Za-z0-9]+)\.(\d+);([A-Z])>\s+(.*)')
voyw=[]
for line in open(EVT,encoding="ascii",errors="ignore"):
    m=loc.match(line.strip())
    if m and m.group(4)=="H":
        t=m.group(5);t=re.sub(r'\{[^}]*\}','',t);t=re.sub(r'[!*]','',t);t=re.sub(r'[,.=-]',' ',t)
        voyw+=[w for w in re.sub(r'[^a-z ]','',t).split() if w]
voy=" ".join(voyw)
# pattern sibilanti palatali per lingua
SIB={
 "Voynich (sh/ch)": (voy, r'sh|ch'),
 "Polacco":  (raw(open(D+r"\pol.txt",encoding="utf-8",errors="ignore").read()), r'sz|cz|rz|dż|dź|ś|ć|ź|ż|ch'),
 "Ceco":     (wiki("cs"), r'š|č|ř|ž|šť'),
 "Croato":   (wiki("hr"), r'š|č|ć|ž|dž'),
 "Rumeno":   (wiki("ro"), r'ș|ț|j|ch|ge|gi'),
 "Latino":   (raw(open(D+r"\caesar.xml",encoding="utf-8",errors="ignore").read()), r'sc[ei]|ch'),
}
print(f"{'lingua':18} {'sib/100char':>12} {'% parole con sib':>18}")
for name,(txt,pat) in SIB.items():
    chars=sum(1 for c in txt if c.isalpha())
    n=len(re.findall(pat,txt))
    ws=[w for w in re.findall(r"[^\s]+",txt) if any(c.isalpha() for c in w)]
    wp=sum(1 for w in ws if re.search(pat,w))
    print(f"{name:18} {100*n/chars:11.1f}  {100*wp/len(ws):16.1f}%")
print("\n-> se Voynich ~ slave e >> latino, l'orecchio coglie un tratto REALE (texture sibilante).")
print("   NB: nel mio 'latino' ho mappato ch->c, sh->s: ho TOLTO proprio il suono slavo!")
