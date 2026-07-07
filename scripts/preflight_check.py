#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


RED_FLAG_TOKENS = {
    "name",
    "phone",
    "address",
    "mrn",
    "patient_id",
    "identity",
    "身份证",
    "住址",
    "姓名",
    "电话",
    "病案号",
}


def sniff_delimiter(path: Path) -> str:
    sample = path.read_text(encoding="utf-8-sig", errors="ignore")[:4096]
    return "\t" if sample.count("\t") > sample.count(",") else ","


def read_header(path: Path) -> list[str]:
    delimiter = sniff_delimiter(path)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, delimiter=delimiter)
        for row in reader:
            if row:
                return [cell.strip() for cell in row]
    return []


def classify_source(path: Path, header: list[str]) -> str:
    lower = path.name.lower()
    joined = " ".join(h.lower() for h in header)
    if "gse" in lower or "geo" in lower:
        return "geo-like"
    if "tcga" in lower or "xena" in lower:
        return "tcga-like"
    if any(token in joined for token in ("symbol", "gene", "sample", "tumor", "normal")):
        return "matrix-like"
    return "unknown"


def detect_privacy(header: list[str]) -> dict:
    matched = [col for col in header if any(token in col.lower() for token in RED_FLAG_TOKENS)]
    level = "restricted" if matched else "internal-deidentified"
    return {"privacy_level": level, "red_flag_columns": matched}


def main() -> None:
    parser = argparse.ArgumentParser(description="Preflight review for transcriptome study inputs.")
    parser.add_argument("input_file", help="CSV/TSV input file to inspect")
    parser.add_argument("--json", action="store_true", help="Emit JSON only")
    args = parser.parse_args()

    path = Path(args.input_file).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"[ERROR] File not found: {path}")

    header = read_header(path)
    source_guess = classify_source(path, header)
    privacy = detect_privacy(header)
    report = {
        "file": str(path),
        "header_preview": header[:12],
        "column_count": len(header),
        "source_guess": source_guess,
        **privacy,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    print("Preflight Review")
    print(f"- File: {report['file']}")
    print(f"- Source guess: {report['source_guess']}")
    print(f"- Columns: {report['column_count']}")
    print(f"- Privacy level: {report['privacy_level']}")
    if report["red_flag_columns"]:
        print(f"- Red-flag columns: {', '.join(report['red_flag_columns'])}")
    else:
        print("- Red-flag columns: none detected")
    print(f"- Header preview: {report['header_preview']}")


if __name__ == "__main__":
    main()
