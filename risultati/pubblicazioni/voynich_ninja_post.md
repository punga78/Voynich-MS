# A dependent-slot generative model that reproduces Voynichese statistics (NOT a solution claim)

> **Up front, to save everyone time:**
> - **This is *not* a solution claim.** I am not reading the text, not proposing a plaintext
>   language, not decoding anything. The opposite: I show the text can be *generated* without any
>   meaning, and I state explicitly that this does **not** prove the text is meaningless.
> - **Tooling disclosure.** The analysis and code were produced with heavy AI assistance (as an
>   engineering/scripting tool). I mention this openly. Crucially, **none of the claims rest on AI
>   judgement** — every number below is a deterministic computation (entropy, cosine) that you can
>   reproduce by running plain-Python scripts (standard library only). Please check it by running
>   it, not by trusting me.
> - **Prior art.** The generative view is not new (Rugg 2004; Timm & Schinner 2019/2020; Stolfi's
>   word grammar). This is an independent, data-driven reconstruction, offered for critique.

Repo (code + data, runnable from the root): **https://github.com/punga78/Voynich-MS**

---

## 1. Framing

Following the argument (voynich.nu) that a credible account should specify *how the text was
produced* — a method that certainly existed, works whether or not the text is meaningful, and must
reproduce the documented properties — I tried the constructive test instead of another decoding.

## 2. Method

- Tokenise the Takahashi (`;H`) interlinear EVA text, herbal section.
- Greedily decompose each word into **prefix + root + suffix** using fixed affix lists from the
  usual inventory (qo-, ch-, sh-, gallows … / -y, -dy, -aiin, -edy …).
- Build a **dependent-slot** generator: sample a root `r ~ P(r)`, then `prefix ~ P(p|r)` and
  `suffix ~ P(s|r)`; concatenate. No semantics, no grille, no source text. (An independent-slot
  variant is included as a baseline.)

## 3. Results (37,658 tokens per column; full pipeline in repo)

| Property | Voynich (real) | Indep. slots | **Dependent slots** | Latin | Latin + substitution cipher |
|---|---|---|---|---|---|
| H2 (char conditional entropy, bits) | 2.15 | 2.66 | **2.15** | 3.30 | 3.30 |
| mean word length | 5.06 | 5.08 | ~5.0 | 6.09 | 6.09 |
| type/token | 0.21 | 0.37 | 0.18 | 0.24 | 0.24 |
| char-trigram cosine to real Voynich | 0.95 (self) | 0.91 | **0.98** | 0.05 | – |

Generated sample (dependent slots):
> `ol qokedy okchafdy ar ar chor qopaiin chain qokiiiody qotol opchedy aiiral oteoram ody`

## 4. Why a substitution cipher is excluded

A 1:1 (or homophonic) substitution is an isomorphism on the symbol stream and **cannot change
n-gram entropy**: Latin sits at H2 ≈ 3.30 with or without enciphering. Voynichese sits at ≈ 2.1–2.3.
So "meaningful text + cipher" cannot, by construction, reach the manuscript's entropy; a generative
process can and does.

## 5. Multi-language falsification (why it isn't a hidden natural language)

- **Conditional entropy** (3,000-word leveled samples): Voynich ≈ 2.3 vs Latin 3.48, Polish 3.52,
  Czech 3.55, Croatian 3.44, Romanian 3.38. Natural languages cluster ≈ 3.3–3.5.
- **Character-n-gram language-ID**: same-language cosine ≈ 0.96–0.99; two *different* real
  languages 0.12–0.61; raw Voynichese's nearest language ≈ 0.11 (below the floor) — an outlier,
  with no Slavic signal. Applying IT/FR/DE/EN reading conventions only shifts it weakly toward
  Latin/Romance, and only because the transliteration key injects Latin. Pronunciation is a
  relabelling; it does not change sequence structure.
- **Function words**: high-frequency grammatical words (lat. *et/in/est*; pol. *i/w/z/się*),
  15–40% of tokens in real text, are ~0 in any transliteration; the commonest Voynich "word" is a
  content-shaped form (`daiin`), not a function word.
- **Sibilant texture**: sh/ch density is high (8.1 per 100 chars vs Polish 6.4, Latin 0.1), which
  explains the auditory "Slavic" impression some report — a surface feature, not Slavic structure.

## 6. What this does and does not show

- It shows a *sufficient* generation method exists and reproduces the key signatures — **meaning is
  not required** to produce Voynichese.
- It does **not** prove the text is meaningless. It shifts the burden: any meaningful-text proposal
  should explain why the text also matches dependent-slot generation, and beat it on the same
  statistics.

## 7. Open questions for the forum (genuinely asking)

1. Does the dependent-slot generator add anything beyond Timm & Schinner's self-citation model?
2. Is my greedy, hand-specified affix decomposition inflating the entropy match? Would a learned
   segmentation change the result?
3. What is the cleanest way to test reproduction of the Currier A/B variation by refitting slot
   weights per scribe (Fagin Davis 2020)?
4. Are there properties (line-level effects, label vs running text, Grove words, etc.) that this
   simple model is known to miss?

Happy to be told where this is wrong or already done. Everything is in the repo; please reproduce
and push back.
