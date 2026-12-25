# A dependent-slot morphological generator reproduces the character-level statistics of Voynichese

*Draft for submission (Cryptologia-style). Bibliographic details marked [verify] must be checked
before submission.*

---

## Abstract

We address the Voynich manuscript (Beinecke MS 408) within the *text-generation* framework
advocated by Zandbergen: rather than proposing a decoding, we ask which production process could
have generated the observed text and whether it reproduces the manuscript's documented
statistical properties. We present a data-driven generator in which the **root conditions both the
prefix and the suffix** (P(prefix|root), P(suffix|root)); its inputs are the manuscript's own
affix and root inventories with their frequencies. Fitted to the whole Takahashi transcription it
matches the character-level conditional entropy (H2 = 2.15 bits), where independent slots do not
(2.66). Fitted to one half of the text and tested on the other, its character-trigram cosine is
0.945, against 0.953 between the two real halves. However, simply resampling real words at random
scores the same (0.946), so these metrics measure word-internal regularity and do not by
themselves single out the slot mechanism; neither process reproduces the manuscript's local word
repetition. We show that a **1:1** substitution of the natural languages sampled cannot yield the
observed entropy (Latin: H2 = 3.30 with and without enciphering), while homophonic and verbose
substitutions do change it and are *not* excluded (cf. Greshko 2025). Across leveled samples of
Latin, Polish, Czech, Croatian and Romanian, conditional entropy clusters at 3.4–3.6 bits, about
1 bit above Voynichese, and a character-n-gram language identifier places raw Voynichese just
below the inter-language similarity floor. The results are compatible with prior generative
accounts (Rugg 2004; Timm and Schinner 2020) but do not decide between generation and
non-trivial encipherment.

**Keywords:** Voynich manuscript; text generation; conditional entropy; morphology; language
identification; cipher.

## 1. Introduction

The Voynich manuscript has attracted many proposed "solutions," most of which (i) posit a
plaintext language, (ii) define a decoding, (iii) apply it to yield a raw text, and (iv)
post-edit that raw text into something readable. As Zandbergen notes, this implicitly requires a
fifteenth-century author who first wrote a meaningful text, then degraded it via the inverse
procedure — an implausible scenario. What certainly existed is a *generation* method. A solution
should therefore exhibit a process that produces text with the manuscript's well-documented
properties: a rigid prefix–root–suffix word structure, anomalously low conditional entropy
relative to natural languages, Zipfian word frequencies, strong local repetition, and the Currier
A/B "language" variation across sections.

## 2. Data

Interlinear EVA transcription (text16e7), restricted to transcriber Takahashi (`;H`); the whole
manuscript, labels included: 37,658 words, of which 11,311 (30%) are on herbal pages. Reference
corpora: Latin (Caesar, *De bello gallico*); Polish (*Pan Tadeusz*, Project Gutenberg #31536);
Czech, Croatian, Romanian (Wikipedia extracts). All normalized (lowercased, diacritics stripped,
letters only).

## 3. Method

Each Voynich word is greedily decomposed into prefix + root + suffix using fixed affix lists
representative of the standard EVA inventory. We estimate P(root), P(prefix|root),
P(suffix|root). The **dependent-slot generator** samples a root, then a prefix and suffix
conditioned on that root, and concatenates them; an **independent-slot** variant (prefix, root,
suffix sampled independently) is included as a baseline. The fitted model holds 2,239 distinct
roots, 4,359 prefix–root and 4,266 root–suffix pairs, so it is far from parameter-free. As a
model-free baseline we **resample** real words at random with replacement. For the cipher controls
we apply to the Latin corpus a random 1:1 alphabet permutation, a homophonic substitution (67
signs, allotted by letter frequency) and a verbose one (each letter becomes a fixed pair of
signs). Metrics: character-level conditional entropy H2 = H(2)−H(1); mean word length; type/token
ratio; character-trigram cosine similarity. H2 is computed **with spaces** unless stated; the
multi-language comparison omits them, which raises the Voynich value from 2.15 to 2.37.
Held-out tests fit on the first half of the text and evaluate on the second. Language
identification uses normalized character-trigram frequency vectors and cosine similarity.

## 4. Results

**Generation (37,658 tokens/condition; fitted on the full text).**

| Property | Voynich | Indep. slots | Dependent slots | Latin | Latin + 1:1 cipher |
|---|---|---|---|---|---|
| H2 (bits) | 2.15 | 2.66 | **2.15** | 3.30 | 3.30 |
| mean word length | 5.06 | 5.08 | 5.07 | 6.09 | 6.09 |
| type/token | 0.21 | 0.37 | 0.18 | 0.24 | 0.24 |
| trigram cosine to first half of Voynich | 0.95* | 0.91 | 0.98† | 0.05 | – |

*second half vs first half. †Not held out: the generator was fitted on text that includes that
half, so this value must not be read as exceeding the real-text reference.

**Held-out test and model-free baseline (means over 5 seeds).**

| Property | Real text | Dependent slots | Resampled real words |
|---|---|---|---|
| H2, fitted on full text | 2.151 | 2.151 | 2.152 |
| H2, fitted on half 1 (real = half 2) | 2.078 | 2.196 | 2.195 |
| trigram cosine to half 2, fitted on half 1 | 0.953 | 0.945 | 0.946 |
| % tokens already attested in the manuscript | 100 | 92.5 | 100 |
| % tokens repeating one of the previous 10 | 7.3 | 2.7 | 3.0 |

The dependent-slot model does no better than resampling words on any of these measures, and both
miss the local repetition of the real text.

**Ciphers applied to Latin.**

| Text | H2 (bits) | mean word length |
|---|---|---|
| Latin, plain or 1:1 substitution | 3.30 | 6.1 |
| Latin, homophonic (67 signs) | 5.02 | 6.1 |
| Latin, verbose (1 letter → 2 signs) | 2.08 | 12.2 |
| Voynich | 2.15 | 5.1 |

Only 1:1 substitution preserves H2. The verbose cipher reaches Voynich-like entropy, although this
simple version fails on word length.

**Multi-language entropy (3,000-word leveled samples, spaces omitted).** Voynich ≈ 2.3 bits; Latin
3.48, Polish 3.52, Czech 3.55, Croatian 3.44, Romanian 3.38.

**Language identification.** Halves of the same corpus: cosine 0.88–0.99 (lowest for the short
Czech sample); distinct-language pairs 0.12–0.61; raw Voynich nearest language = 0.11 (just below
that floor; Croatian lowest, 0.03). Applying IT/FR/DE/EN reading conventions to a Latin-valued
transliteration yields Latin/Romanian matches of 0.14–0.27. These exceed the 0.12 floor, but so
does the transliteration with no reading rules (Latin 0.27): the similarity comes from the
Latin-valued key, and no reading convention increases it.

**The digraphs *sh/ch*.** They occur 8.1 times per 100 characters in EVA, against 6.4 for
postalveolar spellings in Polish and 0.1 in Latin. EVA letters are conventional labels, not known
sounds, so this can only explain why EVA *read aloud* may sound "Slavic"; it is not evidence about
the language.

## 5. Discussion

A dependent-slot process matches the manuscript's word-internal character statistics, and it does
so markedly better than independent slots: the constraint between root and affixes is real. The
match is nevertheless weak evidence for the mechanism. The model is fitted to the same word
inventory it is asked to reproduce, over 90% of its output consists of attested words, and random
resampling of real words scores equally well. Tests that could discriminate must look beyond the
single word: local repetition, line and paragraph position effects, and drift between sections, none
of which an independent word-by-word sampler can produce. The self-citation process of Timm and
Schinner (2020) addresses local repetition directly.

A 1:1 substitution of any language with entropy like those sampled is excluded. Homophonic and
verbose ciphers are not: they alter the n-gram entropy, and Greshko (2025) describes a verbose
homophonic cipher, workable by hand, that turns Latin and Italian into Voynich-like text. Low
conditional entropy and outlier status under language-ID are thus expected both of a generated
text and of some enciphered ones. The Currier A/B variation could be modeled by section- or
scribe-specific slot weights (cf. Davis 2020); we have not tested this.

## 6. Limitations

(i) The generator shows at most that word-internal statistics do not require meaning; it does not
prove the absence of meaning, and it does not reproduce all documented properties, local
repetition in particular. (ii) The greedy affix decomposition is hand-specified and
could inflate the entropy match; a learned segmentation should be tested. (iii) Entropy estimates
are sample-size sensitive; we report leveled samples but larger balanced corpora are desirable.
(iv) The language-ID is a self-built n-gram classifier, not a production system, and the reference
corpora are few and mostly modern. (v) All results depend on the EVA alphabet and on Takahashi's
word divisions.

## 7. Conclusion

Dependent slots describe the internal structure of Voynich words well, and 1:1 encipherment of the
languages sampled is ruled out. The statistics used here do not separate a slot generator from
plain resampling of the vocabulary, nor generation from verbose or homophonic encipherment.
Between-word structure is where these hypotheses can be told apart.

## References (verify all bibliographic details)

- Currier, P. (1976). Papers on the Voynich manuscript.
- Davis, L. F. (2020). How many glyphs and how many scribes? Digital paleography and the Voynich
  manuscript. *Manuscript Studies*, 5(1), 164– [verify end page].
- Greshko, M. (2025). The Naibbe cipher [verify full title]. *Cryptologia*.
  https://doi.org/10.1080/01611194.2025.2566408
- Reddy, S., & Knight, K. (2011). What we know about the Voynich manuscript. *LaTeCH*.
- Rugg, G. (2004). An elegant hoax? A possible solution to the Voynich manuscript. *Cryptologia*, 28(1), 31–46.
- Stolfi, J. (n.d.). Voynich word-structure ("core/mantle/crust") notes. [verify]
- Timm, T., & Schinner, A. (2020). A possible generating algorithm of the Voynich manuscript. *Cryptologia*, 44(1), 1–19. https://doi.org/10.1080/01611194.2019.1596999
- Zandbergen, R. The Voynich manuscript (voynich.nu), text-analysis and "text generation method" sections.
