# A dependent-slot generative model of Voynichese word statistics (NOT a solution claim)

> **Up front, to save everyone time:**
> - **This is *not* a solution claim.** I am not reading the text, not proposing a plaintext
>   language, not decoding anything. I show that its word-internal statistics can be reproduced
>   without any meaning, and I state explicitly that this does **not** prove the text is meaningless.
> - **Tooling disclosure.** The analysis and code were produced with heavy AI assistance (as an
>   engineering/scripting tool). I mention this openly. Crucially, **none of the claims rest on AI
>   judgement** — the numbers below are computations you can reproduce by running plain-Python
>   scripts (standard library only). Please check it by running it, not by trusting me.

Repo (code + data, runnable from the root): **https://github.com/punga78/Voynich-MS**

**TL;DR** — Following Zandbergen's argument that any solution must present a *text-generation
method* (not just a decoding), I built a simple generator from the manuscript's own prefix, root
and suffix inventories, with the **root conditioning the prefix and the suffix**. Fitted to the
whole Takahashi (H) transcription it matches the character-level conditional entropy (H2 = 2.15
bits; independent slots give 2.66). Fitted to one half and tested on the other, its trigram cosine
is 0.945, vs 0.953 between the two real halves. **The catch:** resampling real words at random does
just as well (0.946), and neither reproduces the local repetition of the real text. So this is a
good description of word structure, not proof of the method. A **1:1** substitution of an ordinary
language is excluded (Latin H2 = 3.30 with or without it), but verbose and homophonic ciphers are
**not** (cf. Greshko's Naibbe cipher, 2025). Not claimed as new (cf. Rugg 2004; Timm & Schinner
2020). Code + data below; happy to be told where I'm wrong.

---

## 1. Framing (per voynich.nu)

I take seriously the point that a credible account must specify *how the text was produced*,
because such a method certainly existed, and it must reproduce the documented statistical
properties (word structure, low conditional entropy, A/B "language" variation). So I tried the
constructive test rather than another decoding.

## 2. Method

- Tokenise the Takahashi-transcribed text (interlinear EVA, transcriber `;H`): the whole
  manuscript, labels included (37,658 words, 30% of them on herbal pages).
- Decompose each word greedily into **prefix + root + suffix** using fixed affix lists derived
  from the usual Voynichese inventory (qo-, ch-, sh-, gallows … / -y, -dy, -aiin, -edy …).
- Build empirical distributions and a **dependent** generator: sample a root `r ~ P(r)`, then
  `prefix ~ P(p | r)` and `suffix ~ P(s | r)`. Concatenate. No semantics, no grille, but plenty of
  fitted material: 2,239 distinct roots with their frequencies.
- Baseline with no model at all: resample real words at random, with replacement.

## 3. Results (37,658 words per column; full pipeline in repo)

| Property | Voynich (real) | Gen v1 (independent slots) | **Gen v2 (dependent slots)** | Latin | Latin + 1:1 cipher |
|---|---|---|---|---|---|
| H2 (char conditional entropy, bits, spaces included) | 2.15 | 2.66 | **2.15** | 3.30 | 3.30 |
| mean word length | 5.06 | 5.08 | 5.07 | 6.09 | 6.09 |
| type/token | 0.21 | 0.37 | 0.18 | 0.24 | 0.24 |
| char-trigram cosine to first half of Voynich | 0.95 (2nd half) | 0.91 | 0.98 (not held out) | 0.05 | – |

The 0.98 is inflated, because the generator was fitted on text that includes that half. The fair
comparison (means over 5 seeds):

| Property | Real text | Gen v2 | Resampled real words |
|---|---|---|---|
| H2, fitted on full text | 2.151 | 2.151 | 2.152 |
| trigram cosine to half 2, fitted on half 1 | 0.953 | 0.945 | 0.946 |
| % words already in the manuscript | 100 | 92.5 | 100 |
| % words repeating one of the previous 10 | 7.3 | 2.7 | 3.0 |

Sample of generated text (Gen v2):
> `ol qokedy okchafdy ar ar chor qopaiin chain qokiiiody qotol opchedy aiiral oteoram ody`

## 4. Which ciphers are excluded, and which are not

A 1:1 substitution is an isomorphism on the symbol stream, so it **cannot change the n-gram
entropy**: Latin sits at H2 = 3.30 before and after. That excludes a simple substitution of a
language like those tested. It does not extend to other ciphers. On the same Latin text:

| Cipher | H2 | mean word length |
|---|---|---|
| none, or 1:1 | 3.30 | 6.1 |
| homophonic (67 signs) | 5.02 | 6.1 |
| verbose (1 letter → 2 signs) | 2.08 | 12.2 |
| *Voynich* | *2.15* | *5.1* |

My toy verbose cipher fails on word length, but it reaches the entropy. Greshko's Naibbe cipher
(Cryptologia 2025, doi 10.1080/01611194.2025.2566408) is a far more serious verbose homophonic
example, turning Latin and Italian into Voynich-like text.

## 5. Comparison with natural languages

- **Entropy** (3,000-word leveled samples, spaces omitted, hence 2.3 rather than 2.15): Voynich ≈
  2.3 vs Latin 3.48, Polish 3.52, Czech 3.55, Croatian 3.44, Romanian 3.38. Voynich is ~1 bit below.
- **Automatic language-ID** (character-trigram cosine): halves of the same corpus 0.88–0.99; two
  *different* languages 0.12–0.61; raw Voynich's nearest language = **0.11**, just below that floor
  (Croatian last). National reading conventions (IT/FR/DE/EN) applied to the transliteration give
  Latin/Romanian at 0.14–0.27. That is above the floor, but so is the transliteration with no
  reading rules (0.27): my Latin-valued key puts the similarity there, and no reading adds to it.
- **Frequent words**: *et/in/est* make up 5.1% of the Latin sample and *i/w/z/się* 8.9% of the
  Polish one; the most frequent Voynich words are `daiin` (2.3%), `ol` (1.4%), `chedy` (1.3%). I draw
  no conclusion about function words from this alone.

## 6. What this does and does not show

- It shows that word-internal statistics are captured by slots in which the root constrains the
  affixes, and that they do **not require meaning**. It does **not** prove the text is meaningless.
- It does **not** show that slots are *the* method: resampling the vocabulary scores the same.
- It does **not** exclude verbose or homophonic encipherment.
- What it misses, local repetition (and line or section effects, not modeled here), is where
  competing methods can really be compared.

## 7. Relation to prior work

- Rugg (2004): Cardan-grille generation.
- Timm & Schinner (2020): self-citation / auto-copying generation (Cryptologia 44(1)), which targets
  exactly the local repetition my generator misses.
- Greshko (2025): Naibbe cipher, a verbose homophonic route to Voynich-like text (Cryptologia).
- Stolfi: prefix–midfix–suffix ("core/mantle/crust") word paradigm.
- This post: a *data-driven, dependent-slot* generator with explicit entropy + language-ID controls.

## 8. Reproducibility

All scripts and corpora samples are public (Python standard library only, run from the repo root):
**https://github.com/punga78/Voynich-MS** — see `script/generatore_voynich.py`,
`script/generatore_v2.py`, `script/ngram_langid.py`, `script/slave_romanze.py`,
`script/sibilanti.py`, `script/controlli_bozza.py` (held-out test, baseline, ciphers), plus the
3,000-word leveled samples for
Latin/Polish/Czech/Croatian/Romanian and the Voynich EVA sample in `risultati/campioni_3000/`.

**Questions for the forum:** (1) Does the dependent-slot generator add anything beyond
Timm & Schinner? (2) Which between-word statistics best separate generation from a verbose cipher?
(3) Best way to test reproduction of the Currier A/B variation by refitting slot weights per scribe
(Davis 2020)? (4) Is my greedy, hand-specified affix decomposition driving the entropy match, and
would a learned segmentation change the result? (5) Besides local repetition and line effects, are
there properties (label vs running text, Grove words, etc.) that this simple model is known to miss?

Happy to be told where this is wrong or already done. Everything is in the repo; please reproduce
and push back.
