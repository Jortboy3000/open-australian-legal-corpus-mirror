# Copyright 2023 Umar Butler.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
# TODO: Address all TODOs and remove all explanatory comments
"""Open Australian Legal Corpus: The First and Only Multijurisdictional Open Corpus of Australian Legislative and Judicial Documents"""

import json
import datasets

try:
    import orjson as json
except ImportError:
    import json

_CITATION = """\
@misc{butler-2023-open-australian-legal-corpus,
    author = {Butler, Umar},
    year = {2023},
    title = {Open Australian Legal Corpus},
    publisher = {Hugging Face},
    version = {2.0.0},
    doi = {10.57967/hf/0812},
    url = {https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus}
}
"""

_DESCRIPTION = """\
The Open Australian Legal Corpus is the first and only multijurisdictional open corpus of Australian legislative and judicial documents.

Comprised of 98,712 texts totalling over 40 million lines and 500 million tokens, the Corpus includes almost every in force statute and regulation in the Commonwealth, New South Wales, Queensland, Western Australia, South Australia, Tasmania and Norfolk Island, in addition to thousands of bills and tens of thousands of court and tribunal decisions.

As the largest free and open dataset of its kind to-date, the Corpus is intended to progress the burgeoning field of legal AI research in Australia by allowing researchers to pretrain and finetune machine learning models for downstream natural language processing tasks applied to the Australian legal domain such as document classification, summarisation, information retrieval and question answering.

To ensure its accessibility to as wide an audience as possible, the Corpus and all of its documents are distributed under permissive licences that allow for both commercial and non-commercial usage.
"""

_HOMEPAGE = "https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus"

_LICENSE = """\
The Corpus itself is licensed under a Creative Commons Attribution 4.0 International Licence, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, on the condition that you give appropriate credit to the original author and the source, provide a link to the Creative Commons licence, and indicate if changes were made.

Documents sourced from the Federal Register of Legislation, NSW Legislation, Queensland Legislation, Western Australian Legislation, South Australian Legislation and Tasmanian Legislation were also all licensed under a Creative Commons Attribution 4.0 International Licence at the time of their inclusion in the Corpus. They require specific wordings to be used for attribution, which are provided here.

With regard to documents from the Federal Court of Australia, at the time of scraping, their licence permitted users to download, display, print and reproduce material in an unaltered form for personal, non-commercial use or use within their organisation. It also permitted judgements and decisions or excerpts thereof to be reproduced or published in an unaltered form (including for commercial use), provided that they are acknowledged to be judgements or decisions of the Court or Tribunal, any commentary, head notes or additional information added is clearly attributed to the publisher or organisation and not the Court or Tribunals, and the source from which the judgement was copied is acknowledged.

The unabridged version of this licence is available in LICENCE.md.
"""

_URLS = {
    "train": "corpus.jsonl"
}

class OpenAustralianLegalCorpus(datasets.GeneratorBasedBuilder):
    """Open Australian Legal Corpus: The First and Only Multijurisdictional Open Corpus of Australian Legislative and Judicial Documents"""

    VERSION = datasets.Version("2.0.0")

    DEFAULT_CONFIG_NAME = "train"

    def _info(self):
        return datasets.DatasetInfo(
            description=_DESCRIPTION,
            features=datasets.Features(
                {
                    'text' : datasets.Value('string'),
                    'type' : datasets.Value('string'),
                    'source' : datasets.Value('string'),
                    'citation' : datasets.Value('string'),
                    'url' : datasets.Value('string')
                }
            ),
            homepage=_HOMEPAGE,
            license=_LICENSE,
            citation=_CITATION,
        )

    def _split_generators(self, dl_manager):
        downloaded_files = dl_manager.download_and_extract(_URLS)
        
        return [datasets.SplitGenerator(name=datasets.Split.TRAIN, gen_kwargs={"filepath": downloaded_files["train"]})]

    def _generate_examples(self, filepath):
        with open(filepath, 'r', encoding="utf-8") as file:
            i = -1
            for line in file:
                i += 1
                yield i, json.loads(line)