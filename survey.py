"""Offline evidence search for AI accelerator research notes."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def load(path):
    rows = json.loads(Path(path).read_text(encoding="utf8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty JSON array")
    seen = set()
    for i, row in enumerate(rows, 1):
        for key in ("source", "location", "note"):
            if not isinstance(row, dict) or not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"Row {i} requires {key}")
        identity = (row["source"], row["location"], row["note"])
        if identity in seen:
            raise ValueError(f"Duplicate evidence at row {i}")
        seen.add(identity)
    return rows


def rank(rows, question):
    docs = [tokens(r["note"]) for r in rows]
    freq = Counter(t for doc in docs for t in set(doc))

    def vector(words):
        weights = {t: (1 + math.log(n)) * (1 + math.log((1 + len(rows)) / (1 + freq[t])))
                   for t, n in Counter(words).items() if t in freq}
        norm = math.hypot(*weights.values()) or 1
        return {t: w / norm for t, w in weights.items()}

    query = vector(tokens(question))
    results = []
    for doc, row in zip(docs, rows):
        score = sum(query.get(t, 0) * w for t, w in vector(doc).items())
        if score > 0:
            results.append((score, row))
    return sorted(results, key=lambda pair: -pair[0])


def report(rows, question, limit=5):
    hits = rank(rows, question)[:limit]
    lines = ["# " + question, "", "Scores measure term overlap only. Verify every note against its source."]
    if not hits:
        return "\n".join(lines + ["", "No matching evidence. Try different terms."])
    fields = ("node", "precision", "workload", "measurement")
    for index, (score, row) in enumerate(hits, 1):
        lines += ["", f"## {index}. {row['source']} · {row['location']} ({score:.3f})",
                  "", row["note"], ""]
        lines += [f"- {k.title()} — {row.get(k) or 'unknown'}" for k in fields]
    lines += ["", "## Comparison checks"]
    for key in fields:
        values = [str(r.get(key) or "").strip().lower() for _, r in hits]
        if "" in values:
            lines.append(f"- Missing {key} metadata")
        if len(set(values) - {""}) > 1:
            lines.append(f"- Different {key} values")
    lines.append("Matching labels alone do not establish comparable benchmarks.")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notes")
    parser.add_argument("question")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    try:
        print(report(load(args.notes), args.question, args.limit))
    except (OSError, ValueError) as error:
        parser.error(str(error))
