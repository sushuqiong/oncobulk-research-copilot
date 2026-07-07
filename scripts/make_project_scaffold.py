#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


DIRS = [
    "raw",
    "metadata",
    "scripts",
    "outputs/00_intake",
    "outputs/01_preprocess",
    "outputs/02_deg",
    "outputs/03_immune",
    "outputs/04_validation",
    "reports/methods",
    "reports/captions",
    "reports/figures",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a clean project scaffold for transcriptome studies.")
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--dataset", required=True)
    args = parser.parse_args()

    dataset_dir = Path(args.project_root).expanduser().resolve() / args.dataset
    dataset_dir.mkdir(parents=True, exist_ok=True)

    for rel in DIRS:
        (dataset_dir / rel).mkdir(parents=True, exist_ok=True)

    readme = dataset_dir / "PROJECT_STRUCTURE.txt"
    readme.write_text(
        "\n".join(
            [
                "OncoBulk Research Copilot scaffold",
                f"dataset_dir={dataset_dir}",
                "",
                "raw/            public or de-identified source files",
                "metadata/       group tables, cohort notes, manifest helpers",
                "scripts/        study-local scripts only",
                "outputs/        stage-separated outputs",
                "reports/        methods, captions, figure notes",
            ]
        ),
        encoding="utf-8",
    )
    print(f"[OK] Created scaffold: {dataset_dir}")


if __name__ == "__main__":
    main()
