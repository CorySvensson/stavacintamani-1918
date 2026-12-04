# Comparison conventions (2026-12-04)

- **Units.** Pass A's division of the text into records is adopted for the established text; pass B's records match it
  one for one (123 records: heading, 121 root verses, colophon).
- **Readings.** Every word where the passes differ is listed in `differences.tsv` (made by `diff_passes.py`) and settled
  in `decisions.tsv` from the page image. Where letters were in doubt, a crop was cut from the scan (1000-1200 dpi) and kept in
  `crops/` with the difference number in its name; a decision names its crop and, where useful, a reference crop of the
  same letter form elsewhere on the same press (old-style क्ष; the two-part ण with and without ā).
- **Line-end hyphens.** Where a compound is broken at the end of a printed line, the text keeps the printed line break and
  the hyphen, with no space after the hyphen. 68 of the 75 listed differences concern line-end hyphens: 62 only the space
  after it, and 6 (d049-d054, all on second-scan pages) a printed hyphen that pass A had left out of its text; it is kept.
- **Labels outside the verse.** "( युगलम् )", printed below verse ११८, is an editor's label pairing verses ११७-११८; it is
  recorded in that record's notes, not in its text.
- **Spacing inside verse-number daṇḍas** is normalised to "॥ N ॥".
- **Nothing is corrected.** The established text records what the 1918 page shows, including its numbering slips
  (two verses printed २२, two printed ४७) and नमोस्तु without avagraha (verse १०७); these are marked sic in the notes.
