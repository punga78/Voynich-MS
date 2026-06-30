# A data-driven generative model that reproduces Voynichese (dependent morphological slots)

**TL;DR** — Following Zandbergen's argument that any solution must present a *text-generation
method* (not just a decoding), I built a simple generator whose only ingredients are the
manuscript's own affix inventories, with the **root conditioning the prefix and the suffix**.
On the Takahashi (H) herbal text it reproduces the character-level conditional entropy
**exactly** (H2 = 2.15 bits, real vs generated) and a character-trigram profile that is
**indistinguishable from the real text** (cosine 0.98, vs 0.95 for real-half against real-half).
A meaningful text run through a substitution cipher **cannot** do this — substitution leaves the
source language's entropy untouched (Latin H2 = 3.30 with or without the cipher). I am **not**
claiming this is new (cf. Rugg 2004; Timm & Schinner 2019/2020); it is a data-driven
reconstruction that strengthens the generative view and adds explicit multi-language
falsification. Code + data below; happy to be told where I'm wrong.

---

## 1. Framing (per voynich.nu)

I take seriously the point that a credible account must specify *how the text was produced*,
because such a method certainly existed, and it must reproduce the documented statistical
properties (word structure, low conditional entropy, A/B "language" variation). So I tried the
constructive test rather than another decoding.

## 2. Method

- Tokenise the Takahashi-transcribed text (interlinear EVA, transcriber `;H`), herbal section.
- Decompose each word greedily into **prefix + root + suffix** using fixed affix lists derived
  from the usual Voynichese inventory (qo-, ch-, sh-, gallows … / -y, -dy, -aiin, -edy …).
- Build empirical distributions and a **dependent** generator: sample a root `r ~ P(r)`, then
  `prefix ~ P(p | r)` and `suffix ~ P(s | r)`. Concatenate. No semantics, no grille, no source text.

## 3. Results (37,658 words per column; full pipeline in repo)

| Property | Voynich (real) | Gen v1 (independent slots) | **Gen v2 (dependent slots)** | Latin | Latin + substitution cipher |
|---|---|---|---|---|---|
| H2 (char conditional entropy, bits) | 2.15 | 2.66 | **2.15** | 3.30 | 3.30 |
| mean word length | 5.06 | 5.08 | 5.0 | 6.09 | 6.09 |
| type/token | 0.21 | 0.37 | 0.18 | 0.24 | 0.24 |
| char-trigram cosine to real Voynich | 0.95 (self) | 0.91 | **0.98** | 0.05 | – |

Sample of generated text (Gen v2):
> `ol qokedy okchafdy ar ar chor qopaiin chain qokiiiody qotol opchedy aiiral oteoram ody`

## 4. Why the substitution-cipher route is excluded

A 1:1 (or homophonic) substitution is an isomorphism on the symbol stream: it **cannot change
the n-gram entropy**. Latin sits at H2 ≈ 3.30 before and after enciphering. Voynichese sits at
≈ 2.1–2.3. Therefore "meaningful text + cipher" cannot, by construction, yield the manuscript's
entropy; a generative process can and does.

## 5. Multi-language falsification (why it isn't a hidden natural language)

- **Entropy** (3,000-word leveled samples): Voynich ≈ 2.3 vs Latin 3.48, Polish 3.52, Czech 3.55,
  Croatian 3.44, Romanian 3.38. All natural languages cluster ≈ 3.3–3.5; Voynich is ~1 bit below.
- **Automatic language-ID** (character-trigram cosine): same-language ≈ 0.96–0.99; two *different*
  languages 0.12–0.61; raw Voynich's nearest language = **0.11** (below the floor) — an outlier,
  with no Slavic signal (Croatian last). National reading conventions (IT/FR/DE/EN) applied to the
  transliteration land only on Latin/Romanian, weakly (0.14–0.27), and only because the
  transliteration key injects Latin. Pronunciation is a relabelling; it does not change sequence
  structure.
- **Function words absent**: high-frequency grammatical words (lat. *et/in/est*; pol. *i/w/z/się*),
  which make up 15–40% of tokens in real text, are ~0 in any transliteration; the most frequent
  Voynich "word" is a content-shaped form (`daiin`), not a function word.

## 6. What this does and does not show

- It shows a *sufficient* generation method exists and reproduces the key signatures — i.e.,
  **meaning is not required** to produce Voynichese. It does **not** prove the text is meaningless.
- It does shift the burden: any meaningful-text proposal must explain why the text also matches
  dependent-slot generation, and must beat this simpler account on the same statistics.

## 7. Relation to prior work

- Rugg (2004): Cardan-grille generation.
- Timm & Schinner (2019/2020): self-citation / auto-copying generation (Cryptologia).
- Stolfi: prefix–midfix–suffix ("core/mantle/crust") word paradigm.
- This post: a *data-driven, dependent-slot* generator with explicit entropy + language-ID controls.

## 8. Reproducibility

All scripts and corpora samples are public (Python standard library only, run from the repo root):
**https://github.com/punga78/Voynich-MS** — see `script/generatore_voynich.py`,
`script/generatore_v2.py`, `script/ngram_langid.py`, `script/slave_romanze.py`,
`script/sibilanti.py`, plus the 3,000-word leveled samples for
Latin/Polish/Czech/Croatian/Romanian and the Voynich EVA sample in `risultati/campioni_3000/`.

**Questions for the forum:** (1) Does the dependent-slot generator add anything beyond
Timm & Schinner? (2) Is my greedy affix decomposition biasing the entropy match? (3) Best way to
test reproduction of the Currier A/B variation by refitting slot weights per scribe (Davis 2020)?
