# Clean-room transcription protocol (public history from the first commit)

This repository is built so that its ENTIRE git history can be published. Rules, fixed before the first transcription commit:

1. **Inputs.** The only input is `source/scan.pdf`, the public-domain scan of Kashmir Series of Texts and Studies X, the Stavacintāmaṇi of Bhaṭṭa Nārāyaṇa with the commentary of Kṣemarāja (Srinagar: Kashmir Pratap Steam Press, 1918; edited with notes by Mahāmahopādhyāya Paṇḍit Mukunda Rāma Shāstrī, died 1921) (Internet Archive scan `stavacintmai00nrya`, University of Toronto, Robarts Library); its SHA-256 is in `source/SHA256.txt`. A second scan of the same printing (Digital Library of India, Internet Archive `in.ernet.dli.2015.322379`) may be used only for a page that is missing or unreadable in the first, by a dated amendment below.
2. **Two passes, separated.** `passA/` and `passB/` are made in separate sessions, each without access to the other's files (the second starts only after the first is finished and is given only the scan). Each pass commits every 5 verses.
3. **Nothing private enters history.** Relative paths only; no absolute local paths; no names of other projects; no third-party texts. Author identity on every commit: the author's public name and a non-personal address.
4. **Comparison.** `compare/` diffs the two passes by script and settles every difference from the page image, keeping each image crop and a one-line decision.
5. **Outside check, kept outside.** Any comparison with third-party e-texts is run outside this repository; only our own decisions (verse, scan page, what the page shows) are committed here, never their text.
6. **Disclosure.** The passes are made by an AI model under the author's direction; this is stated in the README. Independence is procedural. Version 1.0 requires an outside human proofreader.
7. **No OCR.** Every letter is read by eye from page images; no OCR engine is run on the scan in either pass.

**Scope of this repository:** the ROOT verses of the Stavacintāmaṇi (the hymns, printed in large type between the commentary), with the work's own colophon; Kṣemarāja's commentary, the editor's matter, the index of verses and running heads are not transcribed.

**Rights check (2026-12-01):** title page read as an image (scan p. 7): "Kashmir Series of Texts and Studies, No. X. The Stava-Chintāmaṇi of Bhaṭṭa Nārāyaṇa with commentary by Kshemarāja, edited with notes by Mahāmahopādhyāya Paṇḍit Mukunda Rāma Shāstrī ... Srinagar: printing at the 'Kashmir Pratap Steam' Press, 1918." The editor died in 1921; the author and commentator are medieval. Public domain in Canada.
