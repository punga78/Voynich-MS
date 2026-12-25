# Voynich-MS — A dependent-slot generative model of Voynichese

A data-driven reconstruction of a **text-generation method** for the Voynich manuscript
(Beinecke MS 408), following René Zandbergen's argument that a credible account must specify
*how the text was produced* and reproduce its documented statistical properties — not merely
propose a decoding.

## Headline result

A generator built from the manuscript's own prefix, root and suffix inventories, with the **root
conditioning the prefix and the suffix**, matches the word-internal character statistics of
Voynichese; independent slots do not:

| Property | Voynich (real) | Independent slots | **Dependent slots** | Latin | Latin + 1:1 cipher |
|---|---|---|---|---|---|
| H2 (char conditional entropy, bits, spaces included) | 2.15 | 2.66 | **2.15** | 3.30 | 3.30 |
| mean word length | 5.06 | 5.08 | 5.07 | 6.09 | 6.09 |
| type/token | 0.21 | 0.37 | 0.18 | 0.24 | 0.24 |
| trigram cosine to first half of Voynich | 0.95 (2nd half) | 0.91 | 0.98 (not held out) | 0.05 | – |

**How far this goes** (`script/controlli_bozza.py`):

- **Held out**, i.e. fitted on one half and tested on the other, the cosine is 0.945, against 0.953
  between the two real halves.
- **Resampling real words at random does equally well** (H2 2.152, held-out cosine 0.946). These
  metrics describe word structure; they do not single out slots as the production method.
- **Local repetition is not reproduced:** 7.3% of real words repeat one of the previous ten, against
  2.7% of generated ones.
- **Only 1:1 substitution is excluded.** It leaves entropy unchanged (Latin stays at 3.30), but a
  verbose cipher brings Latin down to 2.08 and a homophonic one up to 5.02. See also Greshko's Naibbe
  cipher ([Cryptologia 2025](https://doi.org/10.1080/01611194.2025.2566408)).

**This is not a new thesis** (cf. Rugg 2004; Timm & Schinner 2020); it is an independent,
morphology-based reconstruction with multi-language comparisons. Meaning is not required to match
these word-internal statistics, which does not prove that the text is meaningless.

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
python script/controlli_bozza.py         # held-out test, resampling baseline, cipher controls
python script/numeri_primi.py            # prime-number tests (lengths, positions, periods); ~1.5 min on 4 cores
```

Scripts that need the larger corpora (pliny.xml, bible_en.txt, lat_vulgate.txt) are noted in
`dati/SOURCES.md`; the headline generator results run with the included data.

## Comparison with natural languages

- **Entropy:** Voynichese ≈ 2.1–2.4 bits, depending on sample and on whether spaces count, vs
  3.3–3.6 for Latin/Polish/Czech/Croatian/Romanian. This excludes plain or 1:1-enciphered text in
  such languages, not every cipher.
- **Language-ID:** raw Voynichese is an outlier (nearest language ≈ 0.11, just below the 0.12 floor
  between *different* real languages).
- **`sh`/`ch` texture:** 8.1 per 100 EVA characters. EVA letters are conventional labels, not known
  sounds, so this only explains why EVA read aloud can sound "Slavic".
- **Prime numbers:** no trace in lengths, positions or periodicities (`script/numeri_primi.py`).

## Data provenance

- Voynich EVA transcription: community IVTFF interlinear file (Takahashi et al.).
- Latin: *De bello gallico* (Caesar).
- Polish: *Pan Tadeusz* (Project Gutenberg #31536).
- Czech / Croatian / Romanian: Wikipedia article extracts (CC BY-SA).
Please cite the original sources; this repository adds only analysis code and derived samples.

## License

Code: MIT (see `LICENSE`). Bundled third-party texts retain their original licenses/attribution.

## Citation

If you use this, please cite the write-up in `risultati/pubblicazioni/` and link this repository.
