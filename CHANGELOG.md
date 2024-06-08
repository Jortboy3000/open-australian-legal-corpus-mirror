## Changelog 🔄
All notable changes to the Corpus will be documented here. This project adheres to [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Additionally, from version 4.0.0 onwards, the Corpus' versioning adheres to the following policy:
1. Major releases are for when:
    - The file, compression, serialisation or storage format of the Corpus has changed (eg, the Corpus is now stored as multi-part newline-delimited lz4-compressed jsonl files); or
    - Fields have been added, removed, renamed, reordered, have had their types changed or have otherwise been modified.
2. Minor releases are for when:
    - New sources have been added to the Corpus;
    - Sources have been removed from the Corpus;
    - The entire Corpus has been rescraped; or
    - The way in which documents and/or their metadata have been extracted has changed beyond bug fixes (eg, DOCs are now used to obtain documents' text instead of DOCXs, spellchecking is now used to correct potential OCR errors, etc...).
3. Patch releases are for when:
    - New documents from pre-existing sources have been added to the Corpus;
    - Documents no longer in force or that are now unavailable have been removed from the Corpus; or
    - Documents and/or their metadata have been updated to conform to the Corpus' schema (ie, where errors have been corrected).

### [7.0.1] - 2024-06-08
### Added
- Added the full text of ~2k documents from the Federal Register of Legislation database that, due to an error with the database, had their full texts set to 'The service is unavailable.'.

### Changed
- Updated the Corpus on 7–8 June 2024 with version [3.0.0](https://github.com/umarbutler/open-australian-legal-corpus-creator/releases/tag/v3.0.0) of the [Open Australian Legal Corpus Creator](https://github.com/umarbutler/open-australian-legal-corpus-creator).

### [7.0.0] - 2024-06-01
### Added
- Added the `date` field.
- Added the `mime` field for storing the original MIME type of documents.
- Began lightly cleaning texts.
- Added roughly 5.3k documents from the Federal Register of Legislation database that had been missed due to a likely bug in the database.

### Changed
- Recollected the entire Corpus between 25 May and 1 June 2024 with version [3.0.0](https://github.com/umarbutler/open-australian-legal-corpus-creator/releases/tag/v3.0.0) of the [Open Australian Legal Corpus Creator](https://github.com/umarbutler/open-australian-legal-corpus-creator).
- Started lightly cleaning texts.
- Suffixed the ids of documents in the Western Australian legislation database with their version ids, delimited by a slash, in order to make it easier to track changes to documents.
- Started OCRing PDFs instead of using `pdfplumber` as most were poorly OCR'd.

### Removed
- Began filtering out documents with texts that, after being cleaned and stripped of non-alphabetic characters, are less than 9 characters long.
- Improved the removal of empty and restricted decisions from the NSW Caselaw.

### [6.0.0] - 2024-05-18
#### Changed
- Switched from storing documents as arrays back to dictionaries as the slightly reduced memory footprint of the Corpus is not worth breaking the API and making it difficult to incorporate changes to fields after future revisions.

### [5.0.0] - 2024-05-18
#### Added
- Added the `when_scraped` field.

#### Changed
- Switched from storing documents as dictionaries to arrays in order to speed up their serialisation and deserialisation and also to reduce the Corpus' memory footprint.
- Recollected the entire Corpus on 17 and 18 May 2024.

### [4.2.1] - 2024-02-17
#### Changed
- Updated the Corpus on 10 February 2024.

#### Removed
- Removed Commonwealth bills as they are not longer available from the [Federal Register of Legislation](https://www.legislation.gov.au/).

### [4.2.0] - 2023-11-09
#### Added
- Added decisions from the [High Court of Australia](https://eresources.hcourt.gov.au/).

### [4.1.0] - 2023-11-02
#### Added
- Added decisions from [NSW Caselaw](https://www.caselaw.nsw.gov.au/).

### [4.0.1] - 2023-10-30
#### Fixed
- Fixed document citations ending prematurely.

### [4.0.0] - 2023-10-29
#### Added
- Added the `version_id` field.
- Included documents stored as PDFs and DOCXs.
- Included documents from the [Federal Register of Legislation](https://www.legislation.gov.au/) stored as RTFs.
- Included documents from the [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search) encoded as Windows-1252.
- Included documents from the [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search) that were encoded incorrectly by extracting text from their DOCX versions.

#### Changed
- Recollected the Corpus on 29 October 2023.
- Moved the `text` field to the end of each document.

#### Removed
- Removed [history notes](https://legislation.nsw.gov.au/help/inlinehistorynotes) from texts.

#### Fixed
- Better preserved indentation in texts.
- Reduced excessive line breaks in texts.
- Improved the extraction and cleaning of citations.

### [3.1.0] - 2023-09-14
### Changed
- Rescraped the [Western Australian Legislation](https://www.legislation.wa.gov.au/) database on 14 September 2023.

### Fixed
- Ensured that documents from the [Western Australian Legislation](https://www.legislation.wa.gov.au/) database are decoded correctly.

### [3.0.0] - 2023-08-09
#### Added
- Added the `jurisdiction` field.

#### Changed
- Recollected the Corpus on 9 August 2023.
- Set the citation of NSW legislation to be everything before the first occurrence of '(NSW)' in title, with '(NSW)' then being appended to the citation.

#### Fixed
- Removed extra whitespace characters from citations.
- '(Cth)' is no longer added to the end of citations of Norfolk Island legislation.
- '(NSW)' is no longer added to the end of citations that already have '(NSW)' in them.
- Created citations for a number of decisions that were missing them.

### [2.0.0] - 2023-07-01
#### Added
- Added the `citation` field.
- Added this changelog.

#### Changed
- Recollected the Corpus on 1 July 2023.

### [1.0.0] - 2023-06-25
#### Added
- Added 97,750 texts collected from the [Federal Register of Legislation](https://www.legislation.gov.au/), [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search), [NSW Legislation](https://legislation.nsw.gov.au/), [Queensland Legislation](https://www.legislation.qld.gov.au/), [Western Australian Legislation](https://www.legislation.wa.gov.au/), [South Australian Legislation](https://www.legislation.sa.gov.au/) and [Tasmanian Legislation](https://www.legislation.tas.gov.au/) databases.
- Created the `text`, `type`, `source` and `url` fields.

[7.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/e36b7a46953fd09e266876081bcc67f085efb9d4
[6.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/190ddc7ec593a5b9c269002b96aab72cb238c255
[5.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/8c254439062d042a2bfc01739ee645096d0cef4d
[4.2.1]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/fe0cd918dbe0a1fb5afe09cfa682ec3dbc1b94ca
[4.2.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/54261f2eedc37e2e8ce4ba355e5c600f8ae5907e
[4.1.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/6ed009f742004ae8849c139bdf5ac0d830ce63f4
[4.0.1]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/4f54b0696190455b3f4c5651bef721057da15b7b
[4.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/2e7de080bf16c19f155800d80aeceb3199a90434
[3.1.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/141dea6c759627e0145a5e822d43cbd82da0e074
[3.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/0801bc9c1b85022439c5547c1ce862e617fa5cf9
[2.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/3f66924e7304e2e703581ff77f01e49c0a28f55b
[1.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/6fdf5cf8684411fbb2fe9dd4f051468bebf6bbd9