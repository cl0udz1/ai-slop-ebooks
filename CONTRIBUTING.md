# Contributing

This is a compact personal EPUB collection. Additions should preserve its intended reading quality: an immediately engaging opening, distinct genre or voice, complete editorial pass, valid EPUB packaging, meaningful metadata, and a working linked contents page.

## Adding a Book

Place fiction EPUBs in `fiction/` and technology-oriented EPUBs in `technology/`. Use a sortable numeric filename, followed by a short lowercase hyphenated title. Keep all interior assets embedded in the EPUB rather than beside it.

Before committing, verify that the new book opens as an EPUB archive and update the root `README.md`, the relevant catalog under `docs/`, and `CHECKSUMS.sha256`.

```bash
python3 scripts/verify_epubs.py
sha256sum fiction/*.epub technology/*.epub > CHECKSUMS.sha256
```

## Editorial Standards

New editions should be original, complete, and travel-friendly. Avoid placeholder text, generic instructional filler, and duplicate chapters. Fiction needs an intentional ending; factual work should use current, credible sources and make clear where explanation ends and speculation begins. Security content must remain defensive and must not include intrusion, credential theft, malware, or evasion instructions.

## Pull Requests

Describe the book’s genre, reading mood, approximate length, and EPUB validation result. Do not upload unrelated build artifacts, local reader databases, or extracted temporary EPUB directories.
