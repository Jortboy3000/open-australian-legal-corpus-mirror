---
annotations_creators:
- no-annotation
language_creators:
- found
language:
- en
license: cc-by-4.0
size_categories:
- 100K<n<1M
source_datasets:
- Federal Register of Legislation
- Federal Court of Australia
- NSW Legislation
- Queensland Legislation
- Western Australian Legislation
- South Australian Legislation
- Tasmanian Legislation
task_categories:
- text-generation
- fill-mask
task_ids:
- language-modeling
- masked-language-modeling
pretty_name: Open Australian Legal Corpus
license_details: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/blob/main/LICENCE.md
tags:
- legal
language_details: en-AU, en-GB
viewer: false
dataset_info:
  config_name: train
  features:
  - name: version_id
    dtype: string
  - name: type
    dtype: string
  - name: jurisdiction
    dtype: string
  - name: source
    dtype: string
  - name: citation
    dtype: string
  - name: url
    dtype: string
  - name: text
    dtype: string
  splits:
  - name: train
    num_bytes: 4443454270
    num_examples: 109287
  download_size: 4485270607
  dataset_size: 4443454270
---
<!-- To update the above `dataset_info` section, please run the following command: `datasets-cli test open_australian_legal_corpus.py --save_info --all_configs`. -->

# **Open Australian Legal Corpus ‍⚖️**
<a href="https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus" alt="Release"><img src="https://img.shields.io/badge/release-v4.0.1-green"></a>

The Open Australian Legal Corpus is the first and only multijurisdictional open corpus of Australian legislative and judicial documents.

Comprised of 109,287 texts totalling over 30 million lines and 600 million tokens, the Corpus includes almost every in force statute and regulation in the Commonwealth, New South Wales, Queensland, Western Australia, South Australia, Tasmania and Norfolk Island, in addition to thousands of bills and tens of thousands of court and tribunal decisions.

As the largest free and open dataset of its kind to-date, the Corpus is intended to progress the burgeoning field of legal AI research in Australia by allowing researchers to pretrain and finetune machine learning models for downstream natural language processing tasks applied to the Australian legal domain such as document classification, summarisation, information retrieval and question answering.

To ensure its accessibility to as wide an audience as possible, the Corpus and all of its documents are distributed under permissive licences that allow for both non-commercial and commercial usage (see the [Licence 📄](LICENCE.md)).

Those interested in learning more about the Corpus are encouraged to read Umar Butler's accompanying article, [*How I built the largest open database of Australian law*](https://umarbutler.com/how-i-built-the-largest-open-database-of-australian-law/).

## Statistics 📊
The Corpus is comprised of 109,287 documents, totalling 33,532,301 lines and 623,290,051 tokens.

A breakdown of the number of documents by type and source is provided below:
| Source                          |   Primary Legislation |   Secondary Legislation |   Bill |   Decision |   **Total** |
|:--------------------------------|----------------------:|------------------------:|-------:|-----------:|--------:|
| Federal Register of Legislation |                  3,468 |                   25,743 |   7,900 |          0 |**37,111**|
| Federal Court of Australia      |                     0 |                       0 |      0 |      61,455 |**61,455**|
| NSW Legislation                 |                  1,429 |                     799 |      0 |          0 |**2,228**|
| Queensland Legislation          |                   564 |                     427 |   2,234 |          0 |**3,225**|
| Western Australian Legislation  |                   813 |                     757 |      0 |          0 |**1,570**|
| South Australian Legislation    |                   555 |                     471 |    138 |          0 |**1,164**|
| Tasmanian Legislation           |                   861 |                    1,673 |      0 |          0 |**2,534**|
| **Total**                           |**7,690**|**29,870**|**10,272**|**61,455**|**109,287**|

## Structure 🗂️
The Corpus is stored in [corpus.jsonl](corpus.jsonl), a json lines file where each line represents a document consisting of six keys:
| Key | Description |
| --- | --- |
| version_id | A unique identifier for the current version of the document. |
| type | The type of the document. Possible values are `primary_legislation`, `secondary_legislation`, `bill` and `decision`. |
| jurisdiction | The jurisdiction of the document. Possible values are `commonwealth`, `new_south_wales`, `queensland`, `western_australia`, `south_australia`, `tasmania` and `norfolk_island`. |
| source | The source of the document. Possible values are `federal_register_of_legislation`, `federal_court_of_australia`, `nsw_legislation`, `queensland_legislation`, `western_australian_legislation`, `south_australian_legislation` and `tasmanian_legislation`. |
| citation | The title of the document with, in the case of legislation and bills, an abbreviated form of the document's jurisdiction enclosed in parentheses appended. |
| url | A hyperlink to the document. |
| text | The UTF-8 encoded text of the document. |

## Collection 📥
Documents were sourced from the [Federal Register of Legislation](https://www.legislation.gov.au/), [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search), [NSW Legislation](https://legislation.nsw.gov.au/), [Queensland Legislation](https://www.legislation.qld.gov.au/), [Western Australian Legislation](https://www.legislation.wa.gov.au/), [South Australian Legislation](https://www.legislation.sa.gov.au/) and [Tasmanian Legislation](https://www.legislation.tas.gov.au/) databases. Unfortunately, due to licensing restrictions, the [High Court of Australia](https://eresources.hcourt.gov.au/), [Victorian Legislation](https://www.legislation.vic.gov.au/copyright), [ACT Legislation](https://www.legislation.act.gov.au) and [NT Legislation](https://legislation.nt.gov.au/) databases could not be incorporated into the Corpus.

[`Inscriptis`](https://github.com/weblyzard/inscriptis) was used to extract the text of documents stored as HTML, [`pdfplumber`](https://github.com/jsvine/pdfplumber) for PDFs, [`striprtf`](https://github.com/joshy/striprtf) for RTFs and finally [`mammoth`](https://github.com/mwilliamson/python-mammoth) was used to convert DOCXs to HTML before also extracting their text with `Inscriptis`.

The below table provides the date each source was last updated and the types of documents collected:
| Source | Date | Documents |
| --- | --- | --- |
| Federal Register of Legislation | 29 October 2023 | <ul><li>The most recent versions of all in force acts and the Constitution (primary legislation);</li> <li>The most recent versions of all in force legislative instruments, notifiable instruments, administrative arrangements orders and prerogative instruments (secondary legislation); and</li> <li>The as made versions of all bills.</li></ul> |
| Federal Court of Australia | 29 October 2023 | <ul><li>All decisions of the Federal Court of Australia, Industrial Relations Court of Australia, Australian Competition Tribunal, Copyright Tribunal, Defence Force Discipline Appeal Tribunal, Federal Police Disciplinary Tribunal, Trade Practices Tribunal and Supreme Court of Norfolk Island.</li></ul> |
| NSW Legislation | 29 October 2023 | <ul><li>The most recent versions of all in force public and private acts (primary legislation); and</li> <li>The most recent versions of all in force statutory instruments and environmental planning instruments (secondary legislation).</li></ul> |
| Queensland Legislation | 29 October 2023 | <ul><li>The most recent versions of all in force acts (primary legislation);</li> <li>The most recent versions of all in force statutory instruments (secondary legislation); and</li> <li>The as introduced versions of all bills.</li></ul> |
| Western Australian Legislation | 29 October 2023 | <ul><li>The most recent versions of all in force acts (primary legislation); and</li> <li>The most recent versions of all in force subsidiary legislation (secondary legislation).</li></ul> |
| South Australian Legislation | 29 October 2023 | <ul><li>The most recent versions of all in force acts (primary legislation); and</li> <li>The most recent versions of all in force proclamations, policies and regulations (secondary legislation).</li></ul> |
| Tasmanian Legislation | 29 October 2023 | <ul><li>The most recent versions of all in force acts (primary legislation); and</li> <li>The most recent versions of all in force statutory rules (secondary legislation).</li></ul> |

The code used to create and update the Corpus can be found [here](https://github.com/umarbutler/open-australian-legal-corpus-creator).

## Acknowledgements 🙏
In the spirit of reconciliation, the author acknowledges the Traditional Custodians of Country throughout Australia and their connections to land, sea and community. He pays his respect to their Elders past and present and extends that respect to all Aboriginal and Torres Strait Islander peoples today.

The author thanks the [Federal Register of Legislation](https://www.legislation.gov.au/), [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search), [NSW Legislation](https://legislation.nsw.gov.au/), [Queensland Legislation](https://www.legislation.qld.gov.au/), [Western Australian Legislation](https://www.legislation.wa.gov.au/), [South Australian Legislation](https://www.legislation.sa.gov.au/) and [Tasmanian Legislation](https://www.legislation.tas.gov.au/) for all granting him permission to scrape their data.

The author also acknowledges the creators of the many Python libraries relied upon in the development of the Corpus, as well as the makers of the [Pile of Law](https://huggingface.co/datasets/pile-of-law/pile-of-law), which served as a great source of inspiration for this project.

Finally, the author is eternally grateful for the endless support of his wife and her willingness to put up with many a late night spent writing code and quashing bugs.

## Citation 🔖
If you've relied on the Corpus for your work, please cite:
```bibtex
@misc{butler-2023-open-australian-legal-corpus,
    author = {Butler, Umar},
    year = {2023},
    title = {Open Australian Legal Corpus},
    publisher = {Hugging Face},
    version = {4.0.1},
    url = {https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus}
}
```

## Licence 📄
The Corpus itself is licensed under a [Creative Commons Attribution 4.0 International Licence](https://creativecommons.org/licenses/by/4.0/), which permits use, sharing, adaptation, distribution and reproduction in any medium or format, on the condition that you give appropriate credit to the original author and the source, provide a link to the Creative Commons licence, and indicate if changes were made.

Documents sourced from the [Federal Register of Legislation](https://www.legislation.gov.au/Content/Disclaimer#copyright), [NSW Legislation](https://legislation.nsw.gov.au/copyright), [Queensland Legislation](https://www.legislation.qld.gov.au/copyright), [Western Australian Legislation](https://www.legislation.wa.gov.au/legislation/statutes.nsf/copyright.html), [South Australian Legislation](https://www.legislation.sa.gov.au/copyright) and [Tasmanian Legislation](https://www.legislation.tas.gov.au/copyrightanddisclaimer) databases were also all licensed under a [Creative Commons Attribution 4.0 International Licence](https://creativecommons.org/licenses/by/4.0/) at the time of their inclusion in the Corpus. They require specific wordings to be used for attribution, which are provided [here](LICENCE.md). 

With regard to documents from the [Federal Court of Australia](https://www.fedcourt.gov.au/copyright), at the time of scraping, their licence permitted users to download, display, print and reproduce material in an unaltered form for personal, non-commercial use or use within their organisation. It also permitted judgements and decisions or excerpts thereof to be reproduced or published in an unaltered form (including for commercial use), provided that they are acknowledged to be judgements or decisions of the Court or Tribunal, any commentary, head notes or additional information added is clearly attributed to the publisher or organisation and not the Court or Tribunals, and the source from which the judgement was copied is acknowledged.

The complete version of this licence is available [here](LICENCE.md).

## Changelog 🔄
All notable changes to the Corpus will be documented here. This project adheres to [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

### 4.0.1 - 2023-10-30
#### Fixed
- Fixed document citations ending prematurely.

### 4.0.0 - 2023-10-29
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

### 3.1.0 - 2023-09-14
### Changed
- Rescraped the [Western Australian Legislation](https://www.legislation.wa.gov.au/) database on 14 September 2023.

### Fixed
- Ensured that documents from the [Western Australian Legislation](https://www.legislation.wa.gov.au/) database are decoded correctly.

### 3.0.0 - 2023-08-09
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

### 2.0.0 - 2023-07-01
#### Added
- Added the `citation` field.
- Added this changelog.

#### Changed
- Recollected the Corpus on 1 July 2023.

### 1.0.0 - 2023-06-25
#### Added
- Added 97,750 texts collected from the [Federal Register of Legislation](https://www.legislation.gov.au/), [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search), [NSW Legislation](https://legislation.nsw.gov.au/), [Queensland Legislation](https://www.legislation.qld.gov.au/), [Western Australian Legislation](https://www.legislation.wa.gov.au/), [South Australian Legislation](https://www.legislation.sa.gov.au/) and [Tasmanian Legislation](https://www.legislation.tas.gov.au/) databases.
- Created the `text`, `type`, `source` and `url` fields.