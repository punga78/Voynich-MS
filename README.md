# Voynich-MS — A dependent-slot generative model of Voynichese

A data-driven reconstruction of a **text-generation method** for the Voynich manuscript
(Beinecke MS 408), following René Zandbergen's argument that a credible account must specify
*how the text was produced* and reproduce its documented statistical properties — not merely
propose a decoding.

## Headline result

A generator whose only inputs are the manuscript's own affix inventories, with the **root
conditioning the prefix and the suffix**, reproduces the character-level statistics of
Voynichese:

| Property | Voynich (real) | Independent slots | **Dependent slots** | Latin | Latin + substitution cipher |
|---|---|---|---|---|---|
| H2 (char conditional entropy, bits) | 2.15 | 2.66 | **2.15** | 3.30 | 3.30 |
| mean word length | 5.06 | 5.08 | ~5.0 | 6.09 | 6.09 |
| type/token | 0.21 | 0.37 | 0.18 | 0.24 | 0.24 |
| char-trigram cosine to real Voynich | 0.95 (self) | 0.91 | **0.98** | 0.05 | – |

A meaningful text run through a substitution cipher **cannot** match this: substitution is an
isomorphism on the symbol stream and leaves entropy unchanged (Latin stays at 3.30). Only a
generative process reaches the Voynich's low conditional entropy.

**This is not a new thesis** (cf. Rugg 2004; Timm & Schinner 2019/2020); it is an independent,
morphology-based reconstruction with explicit multi-language falsification. It shows that
**meaning is not required** to produce Voynichese — it does not prove the text is meaningless.

## Repository layout

```
script/                 analysis & generation scripts (Python stdlib only)
dati/                   inputs: EVA transcription + small reference corpora
risultati/campioni_3000 3,000-word leveled samples + Voynich transliterations
risultati/pubblicazioni write-ups (Voynich Ninja post, Cryptologia draft)
data SOURCES            see dati/SOURCES.md for larger corpora download links
```

## How to run

Python 3.10+ (standard library only). **Run from the repository root** (paths are relative):

```
python script/generatore_voynich.py     # baseline table (real vs slots vs Latin vs cipher)
python script/generatore_v2.py           # dependent-slot result: H2 = 2.15, cosine 0.98
python script/slave_romanze.py           # conditional entropy across 5 natural languages
python script/sibilanti.py               # postalveolar (sh/ch) density vs Slavic/Latin
python script/ngram_langid.py            # language-ID outlier test (needs bible_en.txt, see SOURCES)
python script/numeri_primi.py            # prime-number tests (lengths, positions, periods); ~1.5 min on 4 cores
```

Scripts that need the larger corpora (pliny.xml, bible_en.txt, lat_vulgate.txt) are noted in
`dati/SOURCES.md`; the headline generator results run with the included data.

## Summary of evidence (why it is not a hidden natural language)

- **Entropy:** Voynichese ≈ 2.1–2.3 bits vs 3.3–3.5 for Latin/Polish/Czech/Croatian/Romanian.
- **Language-ID:** raw Voynichese is an outlier (nearest language ≈ 0.11, below the 0.12 floor
  between *different* real languages); no Slavic signal.
- **Function words** (lat. *et/in/est*; pol. *i/w/z/się*), 15–40% of tokens in real text, are ~0
  in any transliteration; the most frequent Voynich "word" is content-shaped (`daiin`).
- **Sibilant texture** (sh/ch) is high (8.1/100 chars), explaining the auditory "Slavic"
  impression while not implying Slavic structure.

## Data provenance

- Voynich EVA transcription: community IVTFF interlinear file (Takahashi et al.).
- Latin: *De bello gallico* (Caesar) and additional classical Latin.
- Polish: *Pan Tadeusz* (Project Gutenberg #31536).
- Czech / Croatian / Romanian: Wikipedia article extracts (CC BY-SA).
Please cite the original sources; this repository adds only analysis code and derived samples.

## License

Code: MIT (see `LICENSE`). Bundled third-party texts retain their original licenses/attribution.

## Citation

If you use this, please cite the write-up in `risultati/pubblicazioni/` and link this repository.
