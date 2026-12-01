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
- Record 49: printed ॥४७॥ for the 48th verse (४७ appears twice, scan pp. 70, 71); recorded as printed with a sic note. Records 22-23: २२ appears twice (scan pp. 44, 45). From record 23 to 48 the printed numbers therefore run one behind the verse count; from record 50 they agree again with the count minus one (heading = record 1).
