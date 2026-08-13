# AI Slop Ebooks

> A deliberately overstuffed personal EPUB shelf: **20 original books** split between fiction and technology. The name is self-aware; the books aim not to be generic.

This repository combines two complete, travel-ready EPUB collections. Every edition has EPUB 3 metadata, a linked table of contents, chapter structure, embedded cover art, and responsive e-reader typography. The technology collection adds **three interior visual plates** to every book.

## Browse the Shelf

| Library | Books | What it contains | Directory |
| --- | ---: | --- | --- |
| **Travel Library** | 10 | Mystery, historical adventure, cozy crime, dark comedy, speculative fiction, Arctic SF, Gothic fiction, road fiction, folkloric fantasy, and domestic surrealism | [`fiction/`](fiction/) |
| **Signal Shelf** | 10 | AI, defensive cybersecurity, robotics, networks, maintenance, everyday tech, lunar exploration, and technology-centred stories | [`technology/`](technology/) |

## Fiction Collection

| No. | Book | Genre | Approx. words | Mood |
| --- | --- | --- | ---: | --- |
| 01 | *The Hours Between Bells* | Mystery / Speculative Fiction | 14,800 | Atmospheric, eerie, rain-soaked |
| 02 | *Salt for the Moon* | Historical Adventure | 11,240 | Vast, tense, luminous |
| 03 | *The Tomato Season* | Cozy Mystery | 10,581 | Warm, witty, flavorful |
| 04 | *Eleven Very Bad Decisions* | Dark Comedy / Linked Stories | 10,985 | Mischievous, absurd, tender |
| 05 | *The Museum of Borrowed Weather* | Lyrical Speculative Fiction | 12,248 | Dreamlike, intimate, storm-lit |
| 06 | *Blackwater Signal* | Science Fiction Thriller | 16,790 | Cold, claustrophobic, propulsive |
| 07 | *The Brass Animal* | Weird Fiction / Gothic Mystery | 11,779 | Soot-dark, intricate, uncanny |
| 08 | *A Field Guide to Leaving* | Contemporary Road Fiction | 10,909 | Tender, restless, autumnal |
| 09 | *The Ninth Lantern of Kisaragi* | Folkloric Fantasy | 17,003 | Luminous, adventurous, playful |
| 10 | *The Small Apocalypses of Mr. Dallow* | Surreal Literary Fiction | 11,170 | Deadpan, gentle, quietly strange |

## Technology Collection

| No. | Book | Genre | Approx. words | Visuals |
| --- | --- | --- | ---: | --- |
| 01 | *The Machine That Guesses* | Illustrated AI Explainer | 12,281 | Cover + 3 interior plates |
| 02 | *The Zero-Day Ferry* | Cybersecurity Thriller | 19,060 | Cover + 3 interior plates |
| 03 | *Hands That Think* | Illustrated Robotics Explainer | 11,804 | Cover + 3 interior plates |
| 04 | *The Last Patch Window* | Tech Workplace Mystery | 16,076 | Cover + 3 interior plates |
| 05 | *The Cloud Is Not in the Sky* | Illustrated Networks Explainer | 10,744 | Cover + 3 interior plates |
| 06 | *Conveyor Seven Is Singing* | Weird Tech Fiction | 20,333 | Cover + 3 interior plates |
| 07 | *A Pocket Atlas of Useful Wonders* | Illustrated Tech Miscellany | 11,277 | Cover + 3 interior plates |
| 08 | *The Blue Team’s Long Night* | Defensive Cybersecurity Narrative | 12,430 | Cover + 3 interior plates |
| 09 | *No Help Desk on the Moon* | Robotics Adventure / Science Fiction | 16,462 | Cover + 3 interior plates |
| 10 | *The Museum of Obsolete Futures* | Hybrid Tech Fiction and Essays | 17,342 | Cover + 3 interior plates |

## Repository Layout

```text
ai-slop-ebooks/
├── fiction/                 # 10 original fiction EPUBs
├── technology/              # 10 original tech-focused EPUBs
├── docs/
│   ├── FICTION-LIBRARY.md   # Original fiction catalog
│   ├── TECHNOLOGY-LIBRARY.md# Original technology catalog
│   └── REPOSITORY-NOTES.md  # Scope, formats, and verification notes
├── scripts/
│   └── verify_epubs.py      # Offline package integrity verifier
├── CHECKSUMS.sha256         # SHA-256 hashes for the twenty EPUBs
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## Reading the Books

Download any `.epub` and import it into an EPUB reader such as Apple Books, Kobo, Calibre, Thorium Reader, or an e-ink library application. The EPUBs are self-contained: cover art and, where present, interior illustrations are embedded within each file.

## Notes on Technology Titles

The factual titles use compact source notes in the books themselves. Their primary reference material includes NIST’s AI Risk Management Framework, NIST Cybersecurity Framework 2.0, NASA’s robotics material, and Internet Society explanations of the Internet. The cybersecurity titles use a **defensive** perspective and do not contain intrusion, credential-theft, malware, or evasion instructions.

## GitHub Upload

The repository is ready for standard Git hosting. All individual files are well below GitHub’s 100 MB single-file limit; the complete EPUB set is approximately 114 MB. A local Git repository, `.gitattributes`, verification script, hashes, and documentation are included.

```bash
git remote add origin https://github.com/YOUR-ACCOUNT/ai-slop-ebooks.git
git branch -M main
git push -u origin main
```

The repository is prepared locally only; no remote repository has been created or published.

## License

The repository is distributed as **UNLICENSED**. Public visibility does not grant reuse rights. See [`LICENSE`](LICENSE).
