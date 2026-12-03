# Pass A method record

- Start time (UTC): 2026-12-01
- Input: `source/scan.pdf` only (166 pages; an earlier draft of this line said 172). SHA-256 checked against `source/SHA256.txt`.
- Tools: pdftoppm (poppler), ImageMagick montage (contact sheets), python3 with PIL (resizing views), `tools/render.sh`, `tools/crop_a.sh`, `tools/add_record.py`. No OCR engine is run.
- Workflow: 30-40 dpi contact sheets to locate the large-type root verses; 300 dpi grayscale renders (git-ignored `passA/pages/`); each verse read from 400 dpi crops kept in `passA/crops/`.

## Page extent
- End time (UTC): 2026-12-03.
- Scan pp. 1-14: covers, title pages, editor's matter, index of root verses (scan pp. 11-12; not transcribed).
- Scan p. 15: invocation, title, author line, commentator line, the commentator's opening verses 1-3; scan p. 16: commentator's verse 4, then root verse 1.
- Root text: scan pp. 16-133 (printed pp. २-१२९), with printed pp. 88-97 missing from the scan (see decision log). Last root verse (printed १२०) on scan p. 133; the work's colophon on scan p. 134 (printed p. १३०). Scan p. 134 also has the commentator's closing verses and the commentary's colophon, scan p. 135 the editor's verses (all omitted by scope); scan p. 136 blank; scan pp. 137-144 index of verses, pp. 146-161 the editor's summary of the root verses (मूलश्लोकानां संक्षेपेण विषयार्थसंग्रहः), then blanks and cover (not transcribed).
- Final count: 112 records = 1 heading, 109 root verses (positions 1-78 and 91-121 of 121), 1 gap record, 1 colophon. Printed verse numbers run to १२०; with the two slips (२२ twice, ४७ twice) the work has 121 verses by position if the gap holds exactly twelve.

## Decision log
- The numbered verses on scan p. 15 are the commentator's (the printed index starts the root text with सुगिरा चित्त॰); omitted by scope, noted in record 1.
- Verse records 22-23: two consecutive root verses are both printed ॥ २२ ॥ (scan pp. 44, 45). The first is the 21st verse (its commentary ends ॥ २१ ॥; index entry २१); recorded as printed with a sic note.
- Printed verse numbers vs position (record n = verse n-1): verses 1-20 printed 1-20; verse 21 printed २२ (one ahead; sic); verses 22-47 printed 22-47; verse 48 printed ४७ (repeat; sic); from verse 49 the print runs one behind (verse 49 printed ४८, verse 50 printed ४९, ...). Printed numbers are recorded exactly as printed; the shift is to be checked against the printed index (scan pp. 11-13) at the comparison stage.
- Scan gap: source/scan.pdf has 166 pages (not 172). Scan p. 101 is printed page ८७, scan p. 102 printed page ९८: printed pages 88-97 are missing from the scan (running heads of scan pp. 100-166 checked). The root verses printed ७८-८९ fall in the gap and are not in Pass A; a gap record (n = 79.5) marks the place, and record numbers 80-91 are kept free for them. From printed ९० on, record n = printed number + 2 (assuming twelve missing verses and no further slip inside the gap); to be checked when the missing pages are supplied from the second scan by a dated amendment (PROTOCOL rule 1). Scan pp. 102-166 are rendered from a larger page image (about 1712 x 2608 px at 300 dpi) than the earlier pages (1449 x 2308).
- From scan p. 110 the running heads are swapped (versos carry क्षेमराजाचार्यकृतविवृत्युपेतः, rectos स्तवचिन्तामणिः); no effect on the text.
- Record 120 (printed ११८): the line '( युगलम् )' printed below the verse in verse type (marking ११७-११८ as a pair) is kept in the deva after the verse number.
- Record 109 (printed १०७): नमोस्तु is printed without avagraha; recorded as printed (sic).
- Glyph conventions settled at 800-1600 dpi in this stretch: the press's old-style क्ष (loop with a diagonal tail, as in the running head क्षेमराज॰); हृ (open curl inside ह) vs ह्र (closed bowl with a short inner stroke); द is always printed with a tail, which is not a virāma; a vertical stroke directly before a consonant with an arching hook is the stem of ि on that consonant (several places that look like ā at 400 dpi: प्रतिनिधि, कुब्जयितुं, गुणैरधिक).
- Commit messages from verse 51 on name verse positions (record n = position + 1); printed numbers are in each commit's records.
