# Analysis Lanes

This skill is route-first. Pick one lane and stay scoped.

## Lane 1: Preprocess and Grouping

Use when the user needs:

- matrix extraction
- sample table cleanup
- group definition

Deliverables:

- clean dataset manifest
- scaffolded study folder
- preprocessing plan

## Lane 2: DEG Planning

Use when the user has:

- a usable matrix
- case/control or multi-group labels

Decide:

- bulk RNA-seq vs microarray route
- count-like vs normalized input expectations
- whether the user needs only planning or actual execution

## Lane 3: TME / Immune Route

Use when the research question is about:

- immune infiltration
- checkpoint biology
- tumor microenvironment composition
- immune-correlated biomarkers

Use [immune-lane.md](immune-lane.md) in addition to this file.

## Lane 4: Validation / Figure / Report Route

Use when the user already has core results and needs:

- expression validation framing
- figure caption writing
- methods polishing
- parameter table generation

## Lane Selection Heuristics

- Only a `GSE` number: start with Lane 1
- TCGA processed matrix already ready: start with Lane 2
- “只想做免疫浸润”: start with Lane 3
- “已经做完分析，帮我写方法”: start with Lane 4

## Anti-Overreach Rule

Do not force WGCNA, PPI, GSEA, or immune analysis just because they are common. Only route there if the user's research goal calls for it.
