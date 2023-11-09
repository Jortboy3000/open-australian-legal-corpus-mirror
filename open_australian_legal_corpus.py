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
"""Open Australian Legal Corpus: the first and only multijurisdictional open corpus of Australian legislative and judicial documents"""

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
    version = {4.2.0},
    url = {https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus}
}
"""

_DESCRIPTION = """\
The Open Australian Legal Corpus is the first and only multijurisdictional open corpus of Australian legislative and judicial documents.

Comprised of 228,612 texts totalling over 60 million lines and 1.4 billion tokens, the Corpus includes every in force statute and regulation in the Commonwealth, New South Wales, Queensland, Western Australia, South Australia, Tasmania and Norfolk Island, in addition to thousands of bills and hundreds of thousands of court and tribunal decisions.

As the largest free and open database of its kind to date, the Corpus is intended to progress the burgeoning field of legal AI research in Australia by allowing researchers to pretrain and finetune machine learning models for downstream natural language processing tasks applied to the Australian legal domain such as document classification, summarisation, information retrieval and question answering.

To ensure its accessibility to as wide an audience as possible, the Corpus and all its documents are distributed under open source licences that, in most cases, allow for both non-commerical and commerical usage.

Those interested in learning more about the Corpus are encouraged to read Umar Butler's accompanying article, 'How I built the largest open database of Australian law' (available at https://umarbutler.com/how-i-built-the-largest-open-database-of-australian-law/)."""

_HOMEPAGE = "https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus"

_LICENSE = """\
The Corpus itself is licensed under a Creative Commons Attribution 4.0 International Licence, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, on the condition that you give appropriate credit to the original author and the source, provide a link to the Creative Commons licence, and indicate if changes were made.

Documents sourced from the Federal Register of Legislation, NSW Legislation, Queensland Legislation, Western Australian Legislation, South Australian Legislation and Tasmanian Legislation were also all licensed under a Creative Commons Attribution 4.0 International Licence at the time of their inclusion in the Corpus. They require specific wordings to be used for attribution, which are provided here.

With regard to documents from the Federal Court of Australia, at the time of scraping, their licence permitted users to download, display, print and reproduce material in an unaltered form for personal, non-commercial use or use within their organisation. It also permitted judgements and decisions or excerpts thereof to be reproduced or published in an unaltered form (including for commercial use), provided that they are acknowledged to be judgements or decisions of the Court or Tribunal, any commentary, head notes or additional information added is clearly attributed to the publisher or organisation and not the Court or Tribunals, and the source from which the judgement was copied is acknowledged.

The complete version of this licence is available in LICENCE.md."""

_URLS = {
    "train": "corpus.jsonl"
}

class OpenAustralianLegalCorpus(datasets.GeneratorBasedBuilder):
    """Open Australian Legal Corpus: the first and only multijurisdictional open corpus of Australian legislative and judicial documents"""

    VERSION = datasets.Version("4.2.0")

    DEFAULT_CONFIG_NAME = "train"

    def _info(self):
        return datasets.DatasetInfo(
            description=_DESCRIPTION,
            features=datasets.Features(
                {
                    'version_id' : datasets.Value('string'),
                    'type' : datasets.Value('string'),
                    'jurisdiction' : datasets.Value('string'),
                    'source' : datasets.Value('string'),
                    'citation' : datasets.Value('string'),
                    'url' : datasets.Value('string'),
                    'text' : datasets.Value('string'),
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