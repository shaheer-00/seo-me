import argparse
import csv
import io
import json
from pathlib import Path

FIELDS = "id topic primary_keyword secondary_keywords intent difficulty cluster priority block market status".split()

def plan(candidates, existing, limit):
    used = {" ".join(word.casefold().split()) for word in existing}
    output = []
    ranked = sorted(candidates, key=lambda row: (-row.get("relevance", 0), -row.get("impressions", 0)))
    for row in ranked:
        keyword = " ".join(row["primary_keyword"].casefold().split())
        if not keyword or keyword in used:
            continue
        used.add(keyword)
        record = {field: row.get(field, "") for field in FIELDS}
        record.update(id=f"T{len(output)+1:03}", priority=len(output)+1, status="planned",
                      difficulty=row.get("difficulty") if row.get("difficulty_source") else "unknown",
                      block=row.get("block") or "none")
        output.append(record)
        if len(output) == limit:
            break
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(output)
    return buffer.getvalue()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--level", choices=("Growth", "Full"), default="Growth")
    args = parser.parse_args()
    data = json.loads(args.inventory.read_text(encoding="utf-8"))
    print(plan(data["candidates"], data.get("existing", []), 30 if args.level == "Growth" else 100), end="")
