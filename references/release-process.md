# Release Process

Use this lightweight process when publishing a new version of `oncobulk-research-copilot`.

## 1. Update project files

- update `README.md` if workflow lanes, privacy defaults, or output packs changed
- update `CHANGELOG.md`
- update changed files under `references/`, `scripts/`, or `assets/`

## 2. Prepare release notes

Start from:

- `.github/release-template.md`

Keep the final note short, concrete, and public-facing.

## 3. Structure to preserve

A good release note for this repo usually includes:

1. one-sentence summary
2. highlights
3. added
4. improved
5. fixed
6. who this helps
7. recommended next step

## 4. Good style for this repo

- emphasize route-first workflow design
- mention privacy and de-identification boundaries when relevant
- mention methods or paper-writing support when it changed
- avoid describing unclear-license external resources as bundled or redistributed

## 5. Example command flow

```powershell
git add .
git commit -m "Describe the release work"
git push origin main
gh release create vX.Y.Z --title "vX.Y.Z - Short release title" --notes-file release-notes.md
```
