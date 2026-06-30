# Data sources

## Included in this repository (small)
- `text16e7.evt.txt` — Voynich EVA interlinear transcription (IVTFF format, community/Takahashi).
  Transcriber `;H` (Takahashi) is used throughout.
- `corpora_riferimento/caesar.xml`, `lat.txt` — classical Latin (Caesar, *De bello gallico*, and
  additional Latin). Source: Perseus / public-domain Latin texts.
- `corpora_riferimento/pol.txt` — Polish, *Pan Tadeusz* (Adam Mickiewicz), Project Gutenberg #31536.
- `corpora_riferimento/wiki_cs.json`, `wiki_hr.json`, `wiki_ro.json` — Czech / Croatian / Romanian
  Wikipedia article extracts (article "Evropa"/"Europa"), retrieved via the MediaWiki API.
  Text under CC BY-SA; attribute to Wikipedia contributors.

## NOT included (download separately — large)
A few secondary scripts expect these files in `dati/corpora_riferimento/`:

| File | Used by | Where to get it |
|---|---|---|
| `pliny.xml` | `espandi_latino.py`, `espandi_controllo.py`, `latino_polacco_verifica.py` | Perseus Digital Library — Pliny, *Naturalis Historia* (TEI XML) |
| `bible_en.txt` | `ngram_langid.py`, `letture_nazionali.py` | Any public-domain English Bible plain text (e.g. Project Gutenberg KJV) |
| `lat_vulgate.txt` | `phonotattica.py` | Latin Vulgate plain text (public domain) |

The **headline generator results** (`generatore_voynich.py`, `generatore_v2.py`),
the cross-language entropy (`slave_romanze.py`) and the sibilant test (`sibilanti.py`) run with
the included data only.
