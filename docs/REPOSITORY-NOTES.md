# Repository Notes

## Scope

This repository is a curated personal library of twenty original EPUB 3 editions. It retains the two underlying shelves as separate directories so that readers can browse by mood rather than by production date.

| Shelf | Focus | Files | Visual treatment |
| --- | --- | ---: | --- |
| `fiction/` | Original short novels, novellas, and linked stories | 10 EPUBs | Embedded bespoke cover per book |
| `technology/` | Technology explainers, defensive-cyber narratives, robotics, and tech-centred fiction | 10 EPUBs | Embedded bespoke cover plus three interior visual plates per book |

## EPUB Integrity

Every `.epub` is a ZIP-based EPUB 3 package containing a required uncompressed `mimetype` file, container document, OPF metadata package, XHTML reading documents, CSS, navigation document, NCX fallback, and embedded image assets. The technology books include three landscape interior JPEG visual plates, while their covers remain embedded PNGs.

The repository-level verification helper checks the ZIP container and ensures that every book opens as an archive with the expected EPUB `mimetype`. It is deliberately offline and dependency-free.

```bash
python3 scripts/verify_epubs.py
sha256sum -c CHECKSUMS.sha256
```

## Documentation

The original per-shelf catalogs are preserved in [`FICTION-LIBRARY.md`](FICTION-LIBRARY.md) and [`TECHNOLOGY-LIBRARY.md`](TECHNOLOGY-LIBRARY.md). Readers looking for an immediate overview should begin with the root [README](../README.md).

## Content and Attribution

The visible book bylines are fictional publication bylines used to differentiate the books’ voices. All books are English-language original works. Fact-focused technology books contain their own concise source notes; they are explanatory reading, not professional technical, security, legal, or safety advice.
