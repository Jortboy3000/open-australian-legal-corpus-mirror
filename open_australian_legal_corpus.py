# Copyright 2024 Umar Butler.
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
"""Open Australian Legal Corpus: the first and only multijurisdictional open corpus of Australian legislative and judicial documents."""

from typing import Any

import datasets

_VERSION = '5.0.0'

_CITATION = """\
@misc{butler-2024-open-australian-legal-corpus,
    author = {Butler, Umar},
    year = {2024},
    title = {Open Australian Legal Corpus},
    publisher = {Hugging Face},
    version = {5.0.0},
    doi = {10.57967/hf/1771},
    url = {https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus}
}
"""

_DESCRIPTION = """\
The Open Australian Legal Corpus is the first and only multijurisdictional open corpus of Australian legislative and judicial documents.

Comprised of 220,621 texts totalling over 50 million lines and 1.4 billion tokens, the Corpus includes every in force statute and regulation in the Commonwealth, New South Wales, Queensland, Western Australia, South Australia, Tasmania and Norfolk Island, in addition to thousands of bills and hundreds of thousands of court and tribunal decisions.

As the largest free and open database of its kind to date, the Corpus is intended to progress the burgeoning field of legal AI research in Australia by allowing researchers to pretrain and finetune machine learning models for downstream natural language processing tasks applied to the Australian legal domain such as document classification, summarisation, information retrieval and question answering.

To ensure its accessibility to as wide an audience as possible, the Corpus and all its documents are distributed under open source licences that, in most cases, allow for both non-commercial and commercial usage (see the [Licence 📄](https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/blob/main/LICENCE.md)).

Those interested in learning more about the Corpus are encouraged to read Umar Butler's accompanying article, [*How I built the largest open database of Australian law*](https://umarbutler.com/how-i-built-the-largest-open-database-of-australian-law/)."""

_HOMEPAGE = "https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus"

_LICENSE = """\
As a work constituting a collection of documents that have been cleaned, structured, annotated and otherwise processed, the Corpus itself is licensed under the Creative Commons Attribution 4.0 International Licence, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, on the condition that you give appropriate credit to the original author and the source, provide a link to the Creative Commons licence, and indicate if changes were made.

Documents contained within the Corpus are distributed under relatively equally permissive licences that, in most cases, allow for both non-commercial and commercial usage and are available in the complete version of this licence at https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/blob/main/LICENCE.md."""

_URLS = {
    "train": "corpus.jsonl"
}

_FIELDS = {
    'version_id' : datasets.Value('string'),
    'type' : datasets.Value('string'),
    'jurisdiction' : datasets.Value('string'),
    'source' : datasets.Value('string'),
    'citation' : datasets.Value('string'),
    'url' : datasets.Value('string'),
    'when_scraped': datasets.Value('string'),
    'text' : datasets.Value('string'),
}

# Create our document decoder using `msgspec` if possible, otherwise fallback to `orjson`, `ujson` or `json`, in that order.
try:
    import msgspec
    
    class _Document(msgspec.Struct, frozen = True, array_like = True):
        """A document."""
        
        version_id: str
        type: str
        jurisdiction: str
        source: str
        citation: str
        url: str
        when_scraped: str
        text: str
    
    _json_to_doc = msgspec.json.Decoder(_Document).decode
    
    def _decoder(doc: str | bytes) -> dict[str, Any]:
        doc: _Document = _json_to_doc(doc)
        
        return {field: getattr(doc, field) for field in _FIELDS}
    
except ImportError:
    # Fallback to the fastest json deserialiser available.
    for module in ('orjson', 'ujson', 'json'):
        try:
            json = __import__(module)
            
            break
        except ImportError:
            pass
    
    _json_to_list = json.loads
    
    def _decoder(doc: str | bytes) -> dict[str, Any]:
        doc: list = _json_to_list(doc)
        
        return {field: value for field, value in zip(_FIELDS, doc)}

class OpenAustralianLegalCorpus(datasets.GeneratorBasedBuilder):
    """Open Australian Legal Corpus: the first and only multijurisdictional open corpus of Australian legislative and judicial documents"""

    VERSION = _VERSION

    DEFAULT_CONFIG_NAME = "default"

    def _info(self):
        return datasets.DatasetInfo(
            description=_DESCRIPTION,
            features=datasets.Features(_FIELDS),
            homepage=_HOMEPAGE,
            license=_LICENSE,
            citation=_CITATION,
        )

    def _split_generators(self, dl_manager):
        downloaded_files = dl_manager.download_and_extract(_URLS)
        
        return [datasets.SplitGenerator(name=datasets.Split.TRAIN, gen_kwargs={"filepath": downloaded_files["train"]})]

    def _generate_examples(self, filepath):
        with open(filepath, 'rb') as file:
            for i, line in enumerate(file):
                yield i, _decoder(line)