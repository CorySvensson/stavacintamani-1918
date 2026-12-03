# Pass A method record

- Start time (UTC): 2026-12-01
- Input: `source/scan.pdf` only (172 pages). SHA-256 checked against `source/SHA256.txt`.
- Tools: pdftoppm (poppler), ImageMagick montage (contact sheets), python3 with PIL (resizing views), `tools/render.sh`, `tools/crop_a.sh`, `tools/add_record.py`. No OCR engine is run.
- Workflow: 30-40 dpi contact sheets to locate the large-type root verses; 300 dpi grayscale renders (git-ignored `passA/pages/`); each verse read from 400 dpi crops kept in `passA/crops/`.

## Page extent
- Scan pp. 1-14: covers, title pages, editor's matter, index of root verses (scan pp. 11-12; not transcribed).
- Scan p. 15: invocation, title, author line, commentator line, the commentator's opening verses 1-3; scan p. 16: commentator's verse 4, then root verse 1.

## Decision log
- The numbered verses on scan p. 15 are the commentator's (the printed index starts the root text with सुगिरा चित्त॰); omitted by scope, noted in record 1.
- Verse records 22-23: two consecutive root verses are both printed ॥ २२ ॥ (scan pp. 44, 45). The first is the 21st verse (its commentary ends ॥ २१ ॥; index entry २१); recorded as printed with a sic note.
- Printed verse numbers vs position (record n = verse n-1): verses 1-20 printed 1-20; verse 21 printed २२ (one ahead; sic); verses 22-47 printed 22-47; verse 48 printed ४७ (repeat; sic); from verse 49 the print runs one behind (verse 49 printed ४८, verse 50 printed ४९, ...). Printed numbers are recorded exactly as printed; the shift is to be checked against the printed index (scan pp. 11-13) at the comparison stage.
- Scan gap: source/scan.pdf has 166 pages (not 172). Scan p. 101 is printed page ८७, scan p. 102 printed page ९८: printed pages 88-97 are missing from the scan (running heads of scan pp. 100-166 checked). The root verses printed ७८-८९ fall in the gap and are not in Pass A; a gap record (n = 79.5) marks the place, and record numbers 80-91 are kept free for them. From printed ९० on, record n = printed number + 2 (assuming twelve missing verses and no further slip inside the gap); to be checked when the missing pages are supplied from the second scan by a dated amendment (PROTOCOL rule 1). Scan pp. 99-166 are rendered from a larger page image (1712 x 2608 px at 300 dpi) than the earlier pages.
