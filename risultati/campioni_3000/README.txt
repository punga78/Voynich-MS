CAMPIONI USATI NEL CONFRONTO ENTROPIA (PROGRESSI.md §326)

Ogni file contiene le prime 3000 parole del corpus, NORMALIZZATE esattamente come date in pasto
al calcolo di H2 (entropia condizionale dei caratteri):
- minuscolo; rimozione tag XML/markup
- de-accentazione (NFKD, rimozione diacritici; d-barrato->d, l-barrato->l, ss->s)
- j->i, v->u (uso classico latino, applicato uniformemente)
- solo parole di lettere [a-z], lunghezza >=2
Il Voynich e' in EVA grezzo (trascrittore Takahashi ;H), nessuna chiave applicata.

Fonti: voynich = dati/text16e7.evt.txt ; latino = Cesare (caesar.xml) ;
polacco = Pan Tadeusz (Gutenberg #31536) ; ceco/croato/rumeno = estratti Wikipedia (Evropa/Europa).

Risultato H2: latino 3.48, polacco 3.52, ceco 3.55, croato 3.44, rumeno 3.38 ; VOYNICH 2.32.
