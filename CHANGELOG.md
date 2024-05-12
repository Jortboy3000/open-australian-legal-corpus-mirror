## Changelog 🔄
All notable changes to the Corpus will be documented here. This project adheres to [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

### [4.2.1] - 2024-02-17
#### Changed
- Recollected the Corpus on 10 February 2024.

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

[4.2.1]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/fe0cd918dbe0a1fb5afe09cfa682ec3dbc1b94ca
[4.2.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/54261f2eedc37e2e8ce4ba355e5c600f8ae5907e
[4.1.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/commit/6ed009f742004ae8849c139bdf5ac0d830ce63f4
[4.0.1]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/4f54b0696190455b3f4c5651bef721057da15b7b
[4.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/2e7de080bf16c19f155800d80aeceb3199a90434
[3.1.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/141dea6c759627e0145a5e822d43cbd82da0e074
[3.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/0801bc9c1b85022439c5547c1ce862e617fa5cf9
[2.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/3f66924e7304e2e703581ff77f01e49c0a28f55b
[1.0.0]: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/tree/6fdf5cf8684411fbb2fe9dd4f051468bebf6bbd9