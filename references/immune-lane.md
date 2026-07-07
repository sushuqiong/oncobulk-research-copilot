# Immune Lane

Use this route for tumor immune microenvironment questions.

## Appropriate Tasks

- choose between CIBERSORT, ssGSEA, and ESTIMATE
- define immune-focused outputs
- write TME methods text
- interpret immune composition or immune-related biomarkers

## Resource Policy

This skill does not redistribute restricted third-party immune resources.

If a method requires:

- signature matrices
- licensed scripts
- restricted local assets

then:

1. ask for the user's compliant local path or official source
2. record the dependency in the manifest
3. keep the public repo free of that file

## Method Selection Heuristics

- **CIBERSORT-style route**:
  - use when the user wants cell fractions and already has compatible expression input
- **ssGSEA-style route**:
  - use when the user wants enrichment-like immune activity scores
- **ESTIMATE-style route**:
  - use when the user wants stromal/immune score framing

## Required Documentation

For immune analysis, always capture:

- expression input type
- cohort source
- group labels
- method name
- external resource path or source
- any filtering rule applied before interpretation
