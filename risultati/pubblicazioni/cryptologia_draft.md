# A dependent-slot morphological generator reproduces the character-level statistics of Voynichese

*Draft for submission (Cryptologia-style). Bibliographic details marked [verify] must be checked
before submission.*

---

## Abstract

We address the Voynich manuscript (Beinecke MS 408) within the *text-generation* framework
advocated by Zandbergen: rather than proposing a decoding, we ask which production process could
have generated the observed text and whether it reproduces the manuscript's documented
statistical properties. We present a data-driven generator whose inputs are only the manuscript's
empirical affix inventories, in which the **root conditions both the prefix and the suffix**
(P(prefix|root), P(suffix|root)). On the Takahashi-transcribed herbal text the generator
reproduces the character-level conditional entropy exactly (H2 = 2.15 bits) and yields a
character-trigram profile statistically indistinguishable from the real text (cosine 0.98). We
show that a meaningful plaintext processed by any substitution cipher cannot reproduce this
entropy, because substitution preserves source-language n-gram entropy (Latin: H2 = 3.30 with and
without enciphering). We further provide multi-language falsification: across leveled samples of
Latin, Polish, Czech, Croatian and Romanian, natural-language conditional entropy clusters at
3.3–3.5 bits, whereas Voynichese sits ~1 bit lower; and an automatic character-n-gram
language-identifier places raw Voynichese as an outlier below the inter-language similarity floor,
with no Slavic signal. The results corroborate and extend prior generative accounts (Rugg 2004;
Timm and Schinner 2019/2020 [verify]) using an independent, morphology-based mechanism, and they
demonstrate that semantic content is not necessary to account for the text. We discuss limitations:
the result establishes sufficiency, not the impossibility of meaning.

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

Interlinear EVA transcription (text16e7), restricted to transcriber Takahashi (`;H`); herbal
section. Reference corpora: Latin (Caesar; additional classical Latin); Polish (*Pan Tadeusz*,
Project Gutenberg #31536); Czech, Croatian, Romanian (Wikipedia extracts). All normalized
(lowercased, diacritics stripped, letters only).

## 3. Method

Each Voynich word is greedily decomposed into prefix + root + suffix using fixed affix lists
representative of the standard EVA inventory. We estimate P(root), P(prefix|root),
P(suffix|root). The **dependent-slot generator** samples a root, then a prefix and suffix
conditioned on that root, and concatenates them; an **independent-slot** variant (prefix, root,
suffix sampled independently) is included as a baseline. For the cipher control we apply a random
1:1 alphabet permutation to the Latin corpus. Metrics: character-level conditional entropy
H2 = H(2)−H(1); mean word length; type/token ratio; character-trigram cosine similarity to a
held-out Voynich profile. Language identification uses normalized character-trigram frequency
vectors and cosine similarity.

## 4. Results

**Generation (37,658 tokens/condition).**

| Property | Voynich | Indep. slots | Dependent slots | Latin | Latin+cipher |
|---|---|---|---|---|---|
| H2 (bits) | 2.15 | 2.66 | **2.15** | 3.30 | 3.30 |
| mean word length | 5.06 | 5.08 | ~5.0 | 6.09 | 6.09 |
| type/token | 0.21 | 0.37 | 0.18 | 0.24 | 0.24 |
| trigram cosine to Voynich | 0.95* | 0.91 | **0.98** | 0.05 | – |

*real-half vs real-half (self-consistency reference).

**Cipher invariance.** Latin H2 = 3.30 before and after substitution: enciphering a meaningful
text cannot reach the Voynich entropy.

**Multi-language entropy (3,000-word leveled samples).** Voynich ≈ 2.3 bits; Latin 3.48, Polish
3.52, Czech 3.55, Croatian 3.44, Romanian 3.38.

**Language identification.** Same-language cosine 0.96–0.99; distinct-language pairs 0.12–0.61;
raw Voynich nearest language = 0.11 (below floor), no Slavic signal (Croatian lowest, 0.03).
Applying IT/FR/DE/EN reading conventions to a Latin-valued transliteration yields only weak
Latin/Romanian matches (0.14–0.27), attributable to the transliteration key, never to Slavic.

**Sibilant texture.** Postalveolar digraph rate: Voynich 8.1 per 100 characters vs Polish 6.4 and
Latin 0.1 — a real surface feature that explains the auditory "Slavic" impression while not
implying Slavic structure.

## 5. Discussion

A morphological dependent-slot process reproduces the manuscript's character statistics to within
estimation noise and is statistically indistinguishable from the real text at the trigram level,
while a substitution-enciphered natural language is provably excluded by entropy invariance. A
single mechanism accounts for the principal anomalies: outlier status under language-ID (the text
is generated, not a language), low conditional entropy (slot regularity), the absence of
function-word grammar, and the Latinate look / quasi-speech sound of the fillers (drawn from a
Latin-lettered, sibilant-rich inventory). The Currier A/B variation is naturally modeled by
section/scribe-specific slot weights (cf. Fagin Davis 2020 [verify]).

## 6. Limitations

(i) The generator demonstrates *sufficiency*: meaning is not required to produce Voynichese; it
does not prove the absence of meaning. (ii) The greedy affix decomposition is hand-specified and
could inflate the entropy match; a learned segmentation should be tested. (iii) Entropy estimates
are sample-size sensitive; we report leveled samples but larger balanced corpora are desirable.
(iv) The language-ID is a self-built n-gram classifier, not a production system.

## 7. Conclusion

Within the generation framework, the Voynich text is well explained as the output of a
dependent-slot morphological engine. This corroborates earlier generative proposals through an
independent, data-driven route and reframes the burden of proof for meaningful-text solutions.

## References (verify all bibliographic details)

- Currier, P. (1976). Papers on the Voynich manuscript.
- Fagin Davis, L. (2020). How many glyphs and how many scribes? [verify]
- Reddy, S., & Knight, K. (2011). What we know about the Voynich manuscript. *LaTeCH*.
- Rugg, G. (2004). An elegant hoax? A possible solution to the Voynich manuscript. *Cryptologia*, 28(1), 31–46.
- Stolfi, J. (n.d.). Voynich word-structure ("core/mantle/crust") notes. [verify]
- Timm, T., & Schinner, A. (2019/2020). A possible generating algorithm of the Voynich manuscript. *Cryptologia*. [verify]
- Zandbergen, R. The Voynich manuscript (voynich.nu), text-analysis and "text generation method" sections.
