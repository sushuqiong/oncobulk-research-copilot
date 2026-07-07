# Intake Routing

Use this guide to classify the user's starting point before proposing analysis work.

## Route A: GEO accession

Choose this route when the user provides a `GSE` or says:

- “帮我看 GEO 数据”
- “只想提取分组”
- “先判断这个数据集是不是芯片/测序”

Expected outputs:

- dataset card
- source summary
- candidate matrix source
- grouping hypothesis
- recommended next lane

## Route B: TCGA processed matrix

Choose this route when the user provides:

- TCGA cohort name
- Xena matrix
- HTSeq-derived matrix
- already processed expression file

Expected outputs:

- cohort definition
- tumor/normal decision
- downstream route recommendation
- methods-ready metadata summary

## Route C: Local matrix

Choose this route when the user provides:

- hospital matrix
- lab spreadsheet
- private bulk transcriptome result

Before anything else:

1. run privacy review
2. identify whether the file is de-identified
3. record privacy level in the manifest

## Route D: Existing results only

Choose this route when the user already has:

- DEG tables
- enrichment tables
- immune infiltration output
- figure drafts

Skip upstream work. Focus on:

- methods support
- parameter summary
- figure caption generation
- manuscript consistency checks

## Minimum Questions to Resolve Internally

Try to infer these from files first; ask the user only if still ambiguous:

- source type
- platform type: bulk RNA-seq, processed count matrix, or microarray
- whether group labels already exist
- whether the user wants full analysis or one stage only
- whether any local clinical data may be sensitive
