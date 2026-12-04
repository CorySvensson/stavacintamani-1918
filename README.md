# Stavacintāmaṇi of Bhaṭṭa Nārāyaṇa: the root verses of the 1918 Kashmir Series print, transcribed letter by letter from the page images

**Version 0.9: public review draft.** Corrections are welcome (see "Report a correction" below). Version 1.0 follows an independent human proofreading.

**Series:** one of the Akṣara Editions, Sanskrit texts transcribed letter by letter from public-domain prints: https://github.com/CorySvensson/sanskrit-akshara-editions

> *These editions are dedicated to Śiva and Śakti, who answered me in a time of need when all I had to offer was a plea for help. To the sages who first taught these words, the gurus who passed them on, the scribes who copied them leaf by leaf, and the families, temples and libraries who kept them safe over the centuries, so that we may read them today. And to my family, who gave me the time and space to do this work.*
>
> *May all who read them find the same grace.*

**By:** Cory Svensson, computer engineer and independent researcher. Contact: C.J.Svensson@proton.me. ORCID: https://orcid.org/0009-0007-1628-6065.

## What this is
A letter-by-letter transcription of the root verses of the Stavacintāmaṇi, a hymn to Śiva by Bhaṭṭa Nārāyaṇa (121 verses in this print, numbered to १२०), as printed in large type between Kṣemarāja's commentary in Kashmir Series of Texts and Studies X (Srinagar: Kashmir Pratap Steam Press, 1918), edited with notes by Mukunda Rāma Śāstrī (died 1921; the title page spells the name Mukunda Rāma Shāstrī). The print is in the public domain. Kṣemarāja's commentary, the editor's matter, the index of verses and the running heads are not transcribed; the work's title line and its own colophon are.

It records what is printed. The print's verse numbers are kept as printed, including its two slips: the 21st verse is numbered २२ (so २१ never appears) and the 48th is numbered ४७ again, so the last of the 121 verses is numbered १२०. नमोस्तु in verse १०७ is printed without avagraha and kept. It is not a translation and not a critical edition.

The git history of this repository is part of the evidence: every transcription step was committed as it was made (rules in `PROTOCOL.md`, fixed before the first transcription commit; one amendment, dated and explained).

## Files
- `release/`: the established text in Devanagari and IAST (plain text, one unit per line). A hyphen at the end of a printed line is kept, and the next line's letters follow it without a space (`compare/CONVENTIONS.md`).
- `established/text.json`: every unit with its scan page, notes, *sic* flags, doubts raised by either reader, and the decisions that settled it.
- `passA/`, `passB/`: the two independent transcriptions, each with its method and the page crops it used.
- `compare/`: the machine comparison of the two passes (`differences.tsv`, `boundaries.tsv`), every difference settled from the page image (`decisions.tsv`, crops in `compare/crops/`), the conventions (`CONVENTIONS.md`), a cross-check that used an outside e-text only to point at places worth re-reading (`CROSSCHECK.md`), and the scripts (`compare/tools/`).
- `source/SHA256.txt`: the fingerprints of the scans used. The scans are not stored here. The main scan is the Internet Archive scan `stavacintmai00nrya` (University of Toronto, Robarts Library). Printed pages 88-97 are missing from it; they were read from the Digital Library of India scan of the same printing (Internet Archive `in.ernet.dli.2015.322379`, scan pages 101-110), by the dated amendment in `PROTOCOL.md`.

## How to check any unit yourself
1. Download the scans from the Internet Archive and compare their SHA-256 with `source/SHA256.txt`.
2. Look up the unit in `established/text.json`; open the scan given in `scan` (main, or dli) at the page given in `scan_page`, and read it against our text.
3. To rebuild from the two passes, run from the repository root, in order: `python3 compare/diff_passes.py`, `python3 compare/tools/establish.py`, `python3 compare/tools/export_text.py`.

## How the text was settled
The two passes were compared by script word by word. 75 places differed: 62 only in whether a space followed a line-end hyphen; 6 in whether a printed line-end hyphen was written at all (pass A had left out six, all kept as printed); 6 in a reading; 1 in where to put the label "( युगलम् )" printed below verse ११८ (it marks verses ११७-११८ as a pair; it is kept in the notes). The 6 readings were settled from 1000-1200 dpi crops of the page, 4 for pass A and 2 for pass B, with reference letters from the same press where the type is ambiguous (its old-style क्ष, which looks like त्त; its two-part ण, whose upright can look like an ā). The outside cross-check then pointed at 26 places; 8 were re-read on the page and one was corrected: verse ९८ reads यत्प्रसत्तेः, where both passes had read क्त for the press's त्त.

## Limits
- Both passes were made by the same AI system (Claude, an Anthropic model), run as two separate sessions without access to each other's output, under the author's direction. Independence is procedural, and the cross-check shows its limit: both passes misread one conjunct the same way. An outside human proofreader is the condition for version 1.0.
- Nine units carry a recorded doubt (`uncertain` in `established/text.json`). The weakest is verse ८० (from the second scan, which is black and white only): the top of its first line did not print or was lost in the scan, so मुहुर्मुहुर्जगच्चित्र- and स्थितिमूहितुम् are read from the visible lower strokes.
- Third-party e-text readings are not reproduced; only our own decisions are recorded.

## Report a correction
Give the unit number and scan page, and what the page shows. Every accepted correction is listed in `CHANGELOG.md` with its evidence.

## Licence and citation
Transcription, notes and audit files: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`. The 1918 print itself is public domain.

**How to credit** (the attribution requested under CC BY 4.0): "Transcription: Cory Svensson, Akṣara Editions (https://github.com/CorySvensson/stavacintamani-1918), CC BY 4.0". How to cite in scholarship: `CITATION.cff`.
