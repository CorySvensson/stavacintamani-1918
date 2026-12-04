# Pass B method

Start: 2026-12-04T05:14Z.

## Inputs and tools

- Scans only: `source/scan.pdf` (main); `source/scan_dli.pdf` (dli) only for printed pp. 88-97 per the 2026-12-03 amendment.
- Rendering: `pdftoppm` (grayscale PNG). No OCR engine at any point; every letter read by eye from images.
- Helpers written for this pass: `tools/crop300_b.sh` (100 dpi page overview, and crops given in 100 dpi overview coordinates rendered at 400 dpi or higher, for either scan) and `tools/lines_b.py` (lists ink line bands on a 100 dpi render with y extent, to place crops; it only locates text).
- Low-dpi contact sheets (30 dpi, git-ignored in `passB/scratch/`) to locate the work and the large-type root verses.

## Workflow

1. Contact sheets of the whole scan to find the start and end of the work.
2. Per page: 100 dpi overview, then `lines_b.py` for exact line positions, then a 400 dpi crop of each root verse (kept in `passB/crops/`, named `vNNN` by the running count of verses (record n minus 1), `hNNN` for the heading, `cNNN` for the colophon).
3. Doubtful akṣaras: re-crop the word at 800-1600 dpi (crop name with suffix `z`).
4. Records appended to `passB/text.json` with `tools/add_record.py`; commit every 5 verses.

## Conventions

- `deva` keeps the printed line breaks as newline characters, and a printed line-end hyphen is kept as printed.
- Daṇḍas and the verse number exactly as printed (`॥ १ ॥` with spaces as printed).
- The old-style ligature forms of the print (for example the ण that looks like "रा" joined) are written with the standard Unicode letter.
- Anusvāra versus class nasal is written as printed.

## Decision log

- 2026-12-04. Root verses identified by type size: the work's verses are in the largest body type, introduced by Kṣemarāja's prose ("... āha" etc.) and followed by commentary in smaller type. Kṣemarāja's own four opening verses on scan pp. 15-16 (numbered १-४ in a medium type, beginning on p. 15 after the title) are commentary matter and are NOT transcribed.
- 2026-12-04. Heading record: the title block of scan p. 15, "अथ / स्तवचिन्तामणिः । / श्रीभट्टनारायणविरचितः ।". Excluded from it: the invocation line above the ornament ("ओं नमः ..."), which stands over the whole book including the commentary, and the line "श्रीक्षेमराजकृतविवृत्युपेतः ।", which names the commentary.
- 2026-12-04. Spacing inside the verse-number daṇḍas varies in the print (`॥ १६ ॥`, `॥१७॥`, `॥१८ ॥`); each is written as printed.
- 2026-12-04. Digit forms of the large type: १ has the closed upper loop with a tail; २ has the open hook, a small lower loop and a long tail. Compared side by side at 1600 dpi whenever a number is doubtful.
- 2026-12-04. PRINTED-NUMBER ANOMALY: the 21st verse (scan p. 44) is printed ॥२२॥, and the 22nd verse (scan p. 45) is also printed ॥ २२ ॥. Both recorded as 22 (printed_number), with notes. The commentary after the 21st verse ends with २१ (scan p. 45).
- 2026-12-04. PRINTED-NUMBER ANOMALY: the 47th verse (scan p. 70) and the 48th verse (scan p. 71) are both printed ४७; the commentary closing each also ends ॥ ४७ ॥. From the 48th verse on, printed numbers are one below the running sequence (the double २२ earlier had been followed by a correct २३).
- 2026-12-04. Main scan p. 101 has running head ८७; main p. 102 continues the text. Printed pp. ८८-९७ read from scan_dli.pdf pp. 101-110 per the amendment; the running heads seen on scan_dli p. 100 (८७) and p. 101 (८८) confirm DLI page = printed page + 13. The DLI scan is bilevel; where its tops of letters are lost this is marked in "uncertain".
- 2026-12-04. The label "( युगलम् )" printed flush right under verse ११८ (scan p. 127) is recorded in that record's notes, not in deva.
- 2026-12-04. Colophon record: the small-type line "इति श्रीमहामाहेश्वराचार्यवर्यश्रीभट्टनारायणविरचितः स्तवचिन्तामणिः समाप्तः ।" on scan p. 134. Kṣemarāja's closing verses above it (numbered १-३), the block naming the commentary below it, and the editor's verses on scan p. 135 are not transcribed.

## End

End: 2026-12-04T05:40Z.

Extent: main scan pp. 15-134 (title p. 15, first root verse p. 16, last root verse p. 133, colophon p. 134); printed pp. ८८-९७ from scan_dli.pdf pp. 101-110 (records 80-91). Main scan pp. 101 (printed ८७) and 102 (printed ९८) bracket the gap.

Counts: 123 records = 1 heading + 121 verses + 1 colophon. Printed verse numbers run १ to १२०; 121 verses because ४७ is printed twice (the double २२ at the 21st/22nd verses is absorbed by the 21st verse being printed २२ instead of २१, so the run २०, २२, २२, २३ has no २१). Seven records carry an "uncertain" entry (n = 4, 43, 50, 65, 82, 107, 111).
