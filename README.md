---
language:
- en
license: cc-by-4.0
license_details: https://huggingface.co/datasets/umarbutler/open-australian-legal-corpus/blob/main/LICENCE.md
tags:
- legal
annotations_creators:
- no-annotation
language_creators:
- found
language_details: "en-AU, en-GB"
pretty_name: Open Australian Legal Corpus
size_categories:
- 10K<n<100K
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
dataset_info:
  features:
    - name: text
      dtype: string
    - name: type
      dtype: string
    - name: type
      dtype: string
---
