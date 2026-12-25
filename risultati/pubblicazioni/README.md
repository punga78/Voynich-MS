# Voynichese dependent-slot generator — reproducible code & data

Companion repository for the post/paper in this folder. A morphological **dependent-slot** generator
(root conditions prefix and suffix), built from the Voynich manuscript's own prefix, root and suffix
inventories, matches the word-internal character statistics of Voynichese.

## Claim in brief
- H2(real) = H2(dependent-slot generator) = **2.15 bits**; independent slots give 2.66.
- Held-out trigram cosine **0.945**, vs 0.953 between the two real halves. Resampling real words at
  random scores the same, so this does not identify slots as the production method.
- Latin stays at H2 = **3.30** under 1:1 substitution, which is therefore excluded. Verbose and
  homophonic ciphers change H2 and are not excluded.

## Requirements
- Python 3.10+ (standard library only; no third-party packages).

## Data
- `dati/text16e7.evt.txt` — interlinear EVA transcription (Takahashi `;H` used).
- `dati/corpora_riferimento/` — reference corpora:
  - `caesar.xml` (Latin); `lat.txt` (English translation of Caesar, Gutenberg #10657, not used as
    Latin); `pol.txt` (Polish, Gutenberg #31536);
    `wiki_cs.json`, `wiki_hr.json`, `wiki_ro.json` (Czech/Croatian/Romanian Wikipedia extracts).
- `risultati/campioni_3000/` — 3,000-word leveled, normalized samples per language, plus the
  Voynich EVA sample and its Latin-valued transliteration.

## Scripts (in `script/`)
| Script | Produces |
|---|---|
| `generatore_voynich.py` | Main table: real vs independent-slot generator vs Latin vs Latin+cipher (H2, word length, type/token, langid). |
| `generatore_v2.py` | Dependent-slot generator; H2 matches; its 0.98 cosine is not held out. |
| `controlli_bozza.py` | Held-out test, word-resampling baseline, 1:1/homophonic/verbose ciphers, sections used. |
| `ngram_langid.py` | Character-trigram language identification; Voynich as outlier vs real languages. |
| `letture_nazionali.py` | IT/FR/DE/EN reading conventions applied to the transliteration + langid. |
| `slave_romanze.py` | Conditional entropy across Latin/Polish/Czech/Croatian/Romanian vs Voynich. |
| `sibilanti.py` | Postalveolar (sh/ch) density: Voynich vs Slavic vs Latin. |
| `phonotattica.py` | Consonant-cluster legality of the transliteration vs real Latin. |
| `latino_polacco_verifica.py` | Real-word rate and function-word presence (Latin/Polish). |
| `dump_campioni.py`, `traduci_latino_3000.py`, `polonizza.py` | Build the sample files. |

## How to run
```
python script/generatore_voynich.py     # baseline table
python script/generatore_v2.py          # dependent-slot result (H2 = 2.15)
python script/controlli_bozza.py        # held-out test, baseline, cipher controls
python script/ngram_langid.py           # language-ID outlier test
python script/slave_romanze.py          # cross-language entropy
```

## Reproducibility notes
- Random seed fixed (`random.Random(42)`) in the generators.
- Affix lists are hand-specified (see top of each generator); swapping in a learned segmentation
  is an open robustness check.
- Entropy is character-level conditional entropy H2 = H(2) − H(1) over the space-joined token
  stream; estimates are sample-size sensitive (use matched sample sizes when comparing).

## License / data provenance
Voynich transcription and reference corpora are from public sources (Takahashi EVA;
Project Gutenberg; Wikipedia). Cite original sources; this repo adds only analysis code.
