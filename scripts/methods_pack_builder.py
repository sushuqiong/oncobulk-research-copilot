#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


def build_methods(manifest: dict, route: str) -> str:
    dataset = manifest.get("dataset", "the study cohort")
    source_type = manifest.get("source_type", "unknown source")
    disease = manifest.get("disease", "tumor cohort")
    platform = manifest.get("platform", "expression platform")
    grouping = manifest.get("grouping", "user-defined grouping")
    return (
        f"Data for {dataset} were obtained from {source_type} and organized as a {disease} "
        f"transcriptome study. The working input was treated as {platform}. Samples were grouped "
        f"according to {grouping}. A route-first analysis strategy was applied, and only the "
        f"workflow branch relevant to the current objective ({route}) was used. Study metadata, "
        f"routing decisions, and reporting artifacts were recorded in a structured project scaffold "
        f"to support reproducibility and downstream manuscript preparation."
    )


def build_dataset_card(manifest: dict) -> str:
    lines = [
        "# Dataset Card",
        f"- Dataset: {manifest.get('dataset', '')}",
        f"- Source type: {manifest.get('source_type', '')}",
        f"- Disease: {manifest.get('disease', '')}",
        f"- Platform: {manifest.get('platform', '')}",
        f"- Grouping: {manifest.get('grouping', '')}",
        f"- Privacy level: {manifest.get('privacy_level', '')}",
    ]
    notes = manifest.get("notes", "")
    if notes:
        lines.append(f"- Notes: {notes}")
    return "\n".join(lines)


def build_caption(manifest: dict, route: str) -> str:
    dataset = manifest.get("dataset", "study cohort")
    grouping = manifest.get("grouping", "the prespecified groups")
    return (
        f"Figure X. Representative output from the {route} route in {dataset}. "
        f"Samples were compared according to {grouping}, and the visual summary is intended "
        f"to support interpretation in a tumor-focused transcriptome study."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Create methods and report artifacts from a manifest.")
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--route", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    (output_dir / "methods_paragraph.txt").write_text(build_methods(manifest, args.route), encoding="utf-8")
    (output_dir / "dataset_card.md").write_text(build_dataset_card(manifest), encoding="utf-8")
    (output_dir / "figure_caption_pack.txt").write_text(build_caption(manifest, args.route), encoding="utf-8")
    print(f"[OK] Built methods pack in {output_dir}")


if __name__ == "__main__":
    main()
