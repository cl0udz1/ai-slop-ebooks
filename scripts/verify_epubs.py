#!/usr/bin/env python3
"""Verify that the repository's EPUB files have valid ZIP containers and EPUB mimetypes."""
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
books = sorted(list((ROOT / 'fiction').glob('*.epub')) + list((ROOT / 'technology').glob('*.epub')))
errors = []
for book in books:
    try:
        with zipfile.ZipFile(book) as archive:
            bad = archive.testzip()
            first = archive.infolist()[0] if archive.infolist() else None
            if bad:
                raise ValueError(f'corrupt member: {bad}')
            if first is None or first.filename != 'mimetype':
                raise ValueError('mimetype is not the first archive member')
            if first.compress_type != zipfile.ZIP_STORED:
                raise ValueError('mimetype is compressed')
            if archive.read('mimetype') != b'application/epub+zip':
                raise ValueError('unexpected mimetype content')
        print(f'PASS  {book.relative_to(ROOT)}')
    except Exception as exc:
        errors.append(f'FAIL  {book.relative_to(ROOT)} — {exc}')

if not books:
    errors.append('FAIL  no EPUB files found')
for error in errors:
    print(error)
raise SystemExit(1 if errors else 0)
