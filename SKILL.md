---
name: oncobulk-research-copilot
description: >
  Privacy-aware copilot for tumor-focused bulk transcriptome studies. Use when a medical
  graduate student needs help with GEO, TCGA, or local expression matrices; wants to decide
  between preprocessing, DEG, immune microenvironment, validation, or paper-writing routes;
  or needs a reproducible project scaffold, dataset manifest, methods text, parameter summary,
  or figure-caption pack. Triggers include: GEO/GSE, TCGA, tumor vs normal, bulk RNA-seq,
  microarray, expression matrix, DEG, DESeq2, limma, WGCNA, immune infiltration, TME,
  CIBERSORT, ssGSEA, ESTIMATE, methods section, parameter summary, figure caption, and
  thesis-ready transcriptome workflow.
---

# OncoBulk Research Copilot

## Overview

`oncobulk-research-copilot` is a **research-product skill**, not a script dump. It helps tumor-focused medical graduate students decide **what lane to run**, **what not to expose**, and **what to document for reproducibility** before touching downstream analysis.

This skill is most useful when the user has one of these inputs:

- a GEO accession and wants the right analysis route
- a TCGA processed matrix and clinical groups
- a local hospital or lab expression matrix that may contain sensitive fields
- finished analysis outputs but needs methods text, parameter tables, or paper-ready captions

## Core Workflow

1. **Run privacy and scope triage first**
2. **Classify the input source**: GEO, TCGA, local matrix, or finished result files
3. **Choose one lane only**, instead of forcing a giant full-stack pipeline
4. **Create a reproducible scaffold** before analysis-heavy work
5. **Generate methods/report artifacts** alongside analysis decisions

If the user only needs one stage, do not force a full preprocessing pipeline.

## Privacy Gate

Before planning or executing downstream work, inspect whether the request involves:

- patient identifiers
- hospital MRN / admission ID / name / phone / address
- raw clinical spreadsheets with directly identifying columns
- protected local files that are not clearly de-identified

If any of the above may exist:

- pause analysis planning
- ask for de-identification or a safe derived matrix
- keep outputs at the level of counts, normalized matrices, metadata categories, or aggregate summaries
- do not recommend publishing or uploading raw sensitive tables

For public GEO/TCGA data, continue normally but still avoid mixing public and private provenance in one undocumented folder.

Read [references/privacy-safety.md](references/privacy-safety.md) whenever local or clinical data is involved.

## Intake Router

Choose the lane using this rule set:

- **GEO / GSE accession**
  - use `references/intake-routing.md`
  - decide whether the user needs metadata parsing, matrix extraction, preprocessing, or only downstream analysis
- **TCGA processed matrix / Xena export**
  - use `references/analysis-lanes.md`
  - focus on cohort definition, tumor-vs-normal grouping, and downstream DEG / TME / validation
- **Local matrix**
  - run privacy gate first
  - then use `references/intake-routing.md` and `references/analysis-lanes.md`
- **Finished DEG, enrichment, immune, or figure files**
  - skip upstream work
  - use `references/methods-pack.md` and `references/publication-checklist.md`

## Supported Lanes

### 1. Matrix Intake Lane

Use when the user needs:

- GEO metadata parsing
- matrix source selection
- sample-group extraction
- dataset manifest creation
- project scaffold setup

Primary resources:

- [references/intake-routing.md](references/intake-routing.md)
- `scripts/preflight_check.py`
- `scripts/build_dataset_manifest.py`
- `scripts/make_project_scaffold.py`

### 2. Differential Expression Planning Lane

Use when the user has or wants:

- tumor vs normal group design
- case vs control labels
- bulk RNA-seq / microarray downstream route selection
- DEG-ready input contracts

Primary resource:

- [references/analysis-lanes.md](references/analysis-lanes.md)

This skill does not hardcode one statistical engine. It should help the user choose a valid route and define the required inputs.

### 3. Immune Microenvironment Lane

Use when the user wants:

- TME planning
- CIBERSORT / ssGSEA / ESTIMATE route selection
- immune cell result interpretation
- tumor immunology figure or methods support

Primary resource:

- [references/immune-lane.md](references/immune-lane.md)

Do **not** bundle or redistribute third-party restricted immune resources by default. Ask the user for compliant local paths or official sources.

### 4. Methods and Report Lane

Use when the user needs:

- methods paragraphs
- parameter summaries
- dataset cards
- figure captions
- thesis or manuscript support for transcriptome studies

Primary resources:

- [references/methods-pack.md](references/methods-pack.md)
- [references/publication-checklist.md](references/publication-checklist.md)
- `scripts/methods_pack_builder.py`

## Project Contract

For any new study, prefer a clean study folder with:

- one manifest describing source, disease, platform, grouping, and privacy level
- one scripts folder for study-local commands
- one outputs folder separated by stage
- one reports folder for methods text, summaries, and figure captions

Use `scripts/make_project_scaffold.py` to create this structure instead of hand-assembling ad hoc folders.

## Compliance-Aware Resource Policy

This skill intentionally does **not** ship:

- private hospital data
- personal absolute paths
- user-specific project folders
- third-party immune deconvolution assets with unclear redistribution rights

If a downstream workflow requires a restricted resource:

1. ask for a local compliant copy or official source
2. record its path in the dataset manifest
3. keep the public documentation generic

## Recommended Sequence

- local/private study: `privacy-safety.md` -> `preflight_check.py` -> `build_dataset_manifest.py` -> scaffold -> analysis lane
- GEO study: `intake-routing.md` -> manifest -> scaffold -> analysis lane
- TCGA study: manifest -> `analysis-lanes.md` -> optional `immune-lane.md` -> methods pack
- paper-only support: `methods-pack.md` -> `publication-checklist.md` -> `methods_pack_builder.py`

## Files to Read On Demand

- Local/clinical sensitivity or data sharing risk:
  - [references/privacy-safety.md](references/privacy-safety.md)
- GEO/TCGA/local routing and dataset intake:
  - [references/intake-routing.md](references/intake-routing.md)
- DEG and downstream route choice:
  - [references/analysis-lanes.md](references/analysis-lanes.md)
- Tumor immune microenvironment work:
  - [references/immune-lane.md](references/immune-lane.md)
- Methods writing and paper-ready artifacts:
  - [references/methods-pack.md](references/methods-pack.md)
- Final release and manuscript hygiene:
  - [references/publication-checklist.md](references/publication-checklist.md)
