---
annotations_creators:
- no-annotation
language_creators:
- found
language:
- en
license: other
size_categories:
- 100K<n<1M
source_datasets:
- Federal Register of Legislation
- Federal Court of Australia
- High Court of Australia
- NSW Caselaw
- NSW Legislation
- Queensland Legislation
- Western Australian Legislation
- South Australian Legislation
- Tasmanian Legislation
task_categories:
- text-generation
- fill-mask
- text-retrieval
task_ids:
- language-modeling
- masked-language-modeling
- document-retrieval
pretty_name: Open Australian Legal Corpus
license_name: open-australian-legal-corpus
license_link: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/blob/main/LICENCE.md
tags:
- law
- legal
- australia
language_details: en-AU, en-GB
viewer: true
configs:
- config_name: default
  data_files:
  - split: train
    path: corpus.jsonl
dataset_info:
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
  - name: when_scraped
    dtype: string
  - name: text
    dtype: string
  splits:
  - name: train
    num_bytes: 19046846156
    num_examples: 220621
  download_size: 19106844698
  dataset_size: 19046846156
---
<!-- To update the above `dataset_info` section, please run the following command: `datasets-cli test open_australian_legal_corpus.py --save_info --all_configs`. -->

# **Open Australian Legal Corpus ‍⚖️**
<a href="https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus" alt="Release"><img src="https://img.shields.io/badge/release-v5.0.0-green"></a>

The Open Australian Legal Corpus is the first and only multijurisdictional open corpus of Australian legislative and judicial documents.

Comprised of 220,621 texts totalling over 50 million lines and 1.4 billion tokens, the Corpus includes every in force statute and regulation in the Commonwealth, New South Wales, Queensland, Western Australia, South Australia, Tasmania and Norfolk Island, in addition to thousands of bills and hundreds of thousands of court and tribunal decisions.

As the largest free and open database of its kind to date, the Corpus is intended to progress the burgeoning field of legal AI research in Australia by allowing researchers to pretrain and finetune machine learning models for downstream natural language processing tasks applied to the Australian legal domain such as document classification, summarisation, information retrieval and question answering.

To ensure its accessibility to as wide an audience as possible, the Corpus and all its documents are distributed under open source licences that, in most cases, allow for both non-commercial and commercial usage (see the [Licence 📄](LICENCE.md)).

Those interested in learning more about the Corpus are encouraged to read Umar Butler's accompanying article, [*How I built the largest open database of Australian law*](https://umarbutler.com/how-i-built-the-largest-open-database-of-australian-law/).

## Usage 👩‍💻
The Corpus may be streamed or loaded either manually or via the [Hugging Face Datasets](https://huggingface.co/docs/datasets/index) Python library. You are advised to load the Corpus manually as it is significantly faster and far more memory efficient than Datasets, although a little less convenient.

To load the Corpus manually, pip install [`msgspec`](https://github.com/jcrist/msgspec), download [`corpus.jsonl`](corpus.jsonl) and then run the following code:
```python
import msgspec

from typing import Generator

class Doc(msgspec.Struct, frozen = True, array_like = True):
    version_id: str
    type: str
    jurisdiction: str
    source: str
    citation: str
    url: str
    when_scraped: str
    text: str

decoder = msgspec.json.Decoder(Doc).decode

def load_oalc(path: str = 'corpus.jsonl') -> list[Doc]:
    with open(path, 'rb') as file:
        return [decoder(line) for line in file]

def stream_oalc(path: str = 'corpus.jsonl') -> Generator[Doc, None, None]:
    with open(path, 'rb') as file:
        for line in file:
            yield decoder(line)

corpus = stream_oalc() # Change this to `corpus = load_oalc()` if you wish to load the entire Corpus into memory.
doc = next(iter(corpus))
print(doc.citation)
```

If you wish to load the Corpus with Datasets, you may do so by running the following code:
```python
from datasets import load_dataset

corpus = load_dataset('umarbutler/open_australian_legal_corpus', split='train', streaming=True, trust_remote_code=True) # Set `streaming` to `False` if you wish to load the entire corpus into memory.
```

## Statistics 📊
The Corpus is comprised of 220,621 documents, totalling 57,151,746 lines and 1,409,563,514 tokens.

A breakdown of the number of documents by type and source is provided below:
| Source                            | Primary Legislation     | Secondary Legislation     | Bills     | Decisions     | **Total**   |
| :-------------------------------- | ----------------------: | ------------------------: | --------: | ------------: | --------:   |
| Federal Register of Legislation   | 3,797                   | 20,750                    | 0         | 0             | **24,547**  |
| Federal Court of Australia        | 0                       | 0                         | 0         | 62,475        | **62,475**  |
| High Court of Australia           | 0                       | 0                         | 0         | 9,450         | **9,450**   |
| NSW Caselaw                       | 0                       | 0                         | 0         | 113,323       | **113,323** |
| NSW Legislation                   | 1,425                   | 798                       | 0         | 0             | **2,223**   |
| Queensland Legislation            | 567                     | 427                       | 2,271     | 0             | **3,265**   |
| Western Australian Legislation    | 817                     | 767                       | 0         | 0             | **1,584**   |
| South Australian Legislation      | 562                     | 470                       | 192       | 0             | **1,224**   |
| Tasmanian Legislation             | 855                     | 1,675                     | 0         | 0             | **2,530**   |
| **Total**                         | **8,023**               | **24,887**                | **2,463** | **185,248**   | **220,621** |

## Structure 🗂️
The Corpus is stored in [`corpus.jsonl`](corpus.jsonl), a json lines file where every line, including the first line, is an array representing a document consisting of seven required, string-valued fields:
| Index | Field | Description |
| --- | --- | --- |
| 0 | version_id | A unique identifier for the latest known version of the document. |
| 1 | type | The type of the document. Possible values are `primary_legislation`, `secondary_legislation`, `bill` and `decision`. |
| 2 | jurisdiction | The jurisdiction of the document. Possible values are `commonwealth`, `new_south_wales`, `queensland`, `western_australia`, `south_australia`, `tasmania` and `norfolk_island`. |
| 3 | source | The source of the document. Possible values are `federal_register_of_legislation`, `federal_court_of_australia`, `high_court_of_australia`, `nsw_caselaw`, `nsw_legislation`, `queensland_legislation`, `western_australian_legislation`, `south_australian_legislation` and `tasmanian_legislation`. |
| 4 | citation | The title of the document with, in the case of legislation and bills, an abbreviated form of the document's jurisdiction enclosed in parentheses appended. |
| 5 | url | A hyperlink to the latest known version of the document. |
| 6 | when_scraped | The ISO 8601 time zone aware timestamp of when the document was scraped (`YYYY-MM-DDTHH:MM:SS±HH:MM`). |
| 7 | text | The text of the latest known version of the document. |

An example line in `corpus.jsonl` is as follows:
```json
["federal_register_of_legislation:C2004Q00685", "primary_legislation", "commonwealth", "federal_register_of_legislation", "Commonwealth of Australia Constitution Act 1977 (Cth)", "https://www.legislation.gov.au/C2004Q00685/1977-07-29/text", "2024-05-16T23:59:44.965193+10:00", "WHEREAS the people of New South Wales, Victoria, South Australia, Queensland, and Tasmania, humbly relying on the blessing of Almighty God..."]
```

## Collection 📥
Documents were sourced from the [Federal Register of Legislation](https://www.legislation.gov.au/), [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search), [High Court of Australia](https://eresources.hcourt.gov.au/), [NSW Caselaw](https://www.caselaw.nsw.gov.au/), [NSW Legislation](https://legislation.nsw.gov.au/), [Queensland Legislation](https://www.legislation.qld.gov.au/), [Western Australian Legislation](https://www.legislation.wa.gov.au/), [South Australian Legislation](https://www.legislation.sa.gov.au/) and [Tasmanian Legislation](https://www.legislation.tas.gov.au/) databases.

[`Inscriptis`](https://github.com/weblyzard/inscriptis) was used to extract the text of documents stored as HTML, [`pdfplumber`](https://github.com/jsvine/pdfplumber) for PDFs, [`striprtf`](https://github.com/joshy/striprtf) for RTFs and finally [`mammoth`](https://github.com/mwilliamson/python-mammoth) was used to convert DOCXs to HTML before also extracting their text with `Inscriptis`.

The below table provides the date each source was last updated and the types of documents collected:
| Source | Date | Documents |
| --- | --- | --- |
| [Federal Register of Legislation](https://www.legislation.gov.au/) | 17–18 May 2024 | <ul><li>The most recent versions of all in force acts and the Constitution (primary legislation); and</li> <li>The most recent versions of all in force legislative instruments, notifiable instruments, administrative arrangements orders and prerogative instruments (secondary legislation).</li></ul> |
| [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search) | 17–18 May 2024 | <ul><li>All decisions of the Federal Court of Australia, Industrial Relations Court of Australia, Australian Competition Tribunal, Copyright Tribunal, Defence Force Discipline Appeal Tribunal, Federal Police Disciplinary Tribunal, Trade Practices Tribunal and Supreme Court of Norfolk Island.</li></ul> |
| [High Court of Australia](https://eresources.hcourt.gov.au/) | 17–18 May 2024 | <ul><li>All decisions of the High Court of Australia.</li></ul> |
| [NSW Caselaw](https://www.caselaw.nsw.gov.au/) | 17–18 May 2024 | <ul><li>All decisions of the NSW Children's Court, Compensation Court, Court of Appeal, Court of Criminal Appeal, District Court, Drug Court, Industrial Relations Commission, Land and Environment Court, Local Court, Supreme Court, Administrative Decisions Tribunal, Civil and Administrative Tribunal, Dust Diseases Tribunal, Equal Opportunity Tribunal, Fair Trading Tribunal, Legal Services Tribunal, Medical Tribunal and Transport Appeals Boards.</li></ul> |
| [NSW Legislation](https://legislation.nsw.gov.au/) | 17–18 May 2024 | <ul><li>The most recent versions of all in force public and private acts (primary legislation); and</li> <li>The most recent versions of all in force statutory instruments and environmental planning instruments (secondary legislation).</li></ul> |
| [Queensland Legislation](https://www.legislation.qld.gov.au/) | 17–18 May 2024 | <ul><li>The most recent versions of all in force acts (primary legislation);</li> <li>The most recent versions of all in force statutory instruments (secondary legislation); and</li> <li>The as introduced versions of all bills.</li></ul> |
| [Western Australian Legislation](https://www.legislation.wa.gov.au/) | 17–18 May 2024 | <ul><li>The most recent versions of all in force acts (primary legislation); and</li> <li>The most recent versions of all in force subsidiary legislation (secondary legislation).</li></ul> |
| [South Australian Legislation](https://www.legislation.sa.gov.au/) | 17–18 May 2024 | <ul><li>The most recent versions of all in force acts (primary legislation); and</li> <li>The most recent versions of all in force proclamations, policies and regulations (secondary legislation).</li></ul> |
| [Tasmanian Legislation](https://www.legislation.tas.gov.au/) | 17–18 May 2024 | <ul><li>The most recent versions of all in force acts (primary legislation); and</li> <li>The most recent versions of all in force statutory rules (secondary legislation).</li></ul> |

The code used to create and update the Corpus can be found [here](https://github.com/umarbutler/open-australian-legal-corpus-creator).

Those interested in learning more about how the Corpus was built are encouraged to read Umar Butler's accompanying article, [*How I built the largest open database of Australian law*](https://umarbutler.com/how-i-built-the-largest-open-database-of-australian-law/).

## Changelog 🔄
All notable changes to the Corpus are documented in its [Changelog 🔄](CHANGELOG.md).

This project adheres to [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Additionally, from version 4.0.0 onwards, the Corpus' versioning adheres to the following policy:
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

## Licence 📜
As a work constituting a collection of documents that have been cleaned, structured, annotated and otherwise processed, the Corpus itself is licensed under the [Creative Commons Attribution 4.0 International Licence](https://creativecommons.org/licenses/by/4.0/), which permits use, sharing, adaptation, distribution and reproduction in any medium or format, on the condition that you give appropriate credit to the original author and the source, provide a link to the Creative Commons licence, and indicate if changes were made.

Documents contained within the Corpus are distributed under relatively equally permissive licences that, in most cases, allow for both non-commercial and commercial usage and are available in the complete version of this licence [here](LICENCE.md).

## Citation 🔖
If you've relied on the Corpus for your work, please cite:
```bibtex
@misc{butler-2024-open-australian-legal-corpus,
    author = {Butler, Umar},
    year = {2024},
    title = {Open Australian Legal Corpus},
    publisher = {Hugging Face},
    version = {5.0.0},
    doi = {10.57967/hf/1771},
    url = {https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus}
}
```

## Acknowledgements 🙏
In the spirit of reconciliation, the author acknowledges the Traditional Custodians of Country throughout Australia and their connections to land, sea and community. He pays his respect to their Elders past and present and extends that respect to all Aboriginal and Torres Strait Islander peoples today.

The author thanks the [Federal Register of Legislation](https://www.legislation.gov.au/), [Federal Court of Australia](https://www.fedcourt.gov.au/digital-law-library/judgments/search), [High Court of Australia](https://eresources.hcourt.gov.au/), [NSW Caselaw](https://www.caselaw.nsw.gov.au/), [NSW Legislation](https://legislation.nsw.gov.au/), [Queensland Legislation](https://www.legislation.qld.gov.au/), [Western Australian Legislation](https://www.legislation.wa.gov.au/), [South Australian Legislation](https://www.legislation.sa.gov.au/) and [Tasmanian Legislation](https://www.legislation.tas.gov.au/) for all granting him permission to scrape their data.

The author also acknowledges the creators of the many Python libraries relied upon in the creation of the Corpus, as well as the makers of the [Pile of Law](https://huggingface.co/datasets/pile-of-law/pile-of-law), which served as a key source of inspiration for the Corpus.

Finally, the author is eternally grateful for the endless support of his wife and her willingness to put up with many a late night spent writing code and quashing bugs.