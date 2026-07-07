#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a transcriptome dataset manifest.")
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--dataset", required=True)
    parser.add_argument("--source-type", required=True, choices=["geo", "tcga", "local", "results-only"])
    parser.add_argument("--disease", default="")
    parser.add_argument("--platform", default="")
    parser.add_argument("--grouping", default="")
    parser.add_argument("--privacy-level", default="public", choices=["public", "internal-deidentified", "restricted"])
    parser.add_argument("--notes", default="")
    args = parser.parse_args()

    project_root = Path(args.project_root).expanduser().resolve()
    dataset_dir = project_root / args.dataset
    manifest_path = dataset_dir / "dataset_manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)

    manifest = {
        "dataset": args.dataset,
        "dataset_dir": str(dataset_dir),
        "source_type": args.source_type,
        "disease": args.disease,
        "platform": args.platform,
        "grouping": args.grouping,
        "privacy_level": args.privacy_level,
        "notes": args.notes,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }

    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[OK] Wrote manifest: {manifest_path}")


if __name__ == "__main__":
    main()
