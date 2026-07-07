# Privacy and Safety

This skill is allowed to support medical research workflows, but it is not allowed to expose patient-identifiable data.

## Red Flags

Treat the dataset as sensitive if it contains or may contain:

- patient name
- phone number
- national ID / MRN / admission number
- exact address
- exact birth date
- raw export from hospital information systems

## Safe Defaults

- keep only analysis-ready sample IDs
- prefer category variables over raw clinical narrative
- store privacy level in the dataset manifest
- do not recommend uploading raw local clinical tables to public repos
- do not mix public GEO/TCGA files and private hospital files without clear documentation

## Output Policy

Safe public outputs usually include:

- expression matrix with non-identifying sample IDs
- group metadata with coded labels
- aggregate summaries
- methods text
- figure captions

Unsafe outputs include:

- raw patient roster
- direct identifiers
- unpublished private clinical tables with traceable IDs

## Suggested Privacy Levels

- `public`: GEO, TCGA, and clearly public derivative files
- `internal-deidentified`: local study files with coded sample IDs
- `restricted`: files needing user confirmation before any downstream automation

## If Unsure

Pause and ask the user for confirmation that:

- the file is de-identified
- publishing or uploading derivative outputs is acceptable
- no PHI is present in the working copy
