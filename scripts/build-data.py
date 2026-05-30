#!/usr/bin/env python3
"""Clean llm-generation-times.csv and export comparison.json for the static site."""

import csv
import io
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / "langpal-elysia" / "llm-generation-times.csv"
DST = ROOT / "data" / "comparison.json"


def clean_csv(content: str) -> str:
    content = re.sub(
        r"^(timestamp,provider,inputText,model,output,durationMs\n)+",
        "timestamp,provider,inputText,model,output,durationMs\n",
        content,
    )
    content = re.sub(
        r"\ntimestamp,provider,inputText,model,output,durationMs\n",
        "\n",
        content,
    )
    content = re.sub(
        r"(\d+\.\d+)timestamp,provider,inputText,model,output,durationMs\n",
        r"\1\n",
        content,
    )
    return content


def parse_rows(content: str) -> list[dict]:
    rows = []
    for row in csv.DictReader(io.StringIO(content)):
        duration = row["durationMs"]
        if "timestamp" in duration:
            duration = duration.split("timestamp")[0]
        try:
            rows.append(
                {
                    "timestamp": row["timestamp"],
                    "provider": row["provider"],
                    "inputText": row["inputText"],
                    "model": row["model"],
                    "output": row["output"],
                    "durationMs": round(float(duration), 2),
                }
            )
        except (KeyError, ValueError):
            continue
    return rows


def main() -> None:
    content = clean_csv(SRC.read_text(encoding="utf-8"))
    rows = parse_rows(content)
    DST.parent.mkdir(parents=True, exist_ok=True)
    DST.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(rows)} rows to {DST}")


if __name__ == "__main__":
    main()
