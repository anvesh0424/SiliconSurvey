# SiliconSurvey

**Pre-alpha** · Offline research assistant for reading AI accelerator and VLSI papers.

Which papers discuss reducing memory traffic, and did they use the same precision and workload? SiliconSurvey ranks your own reading notes and flags differences that deserve a second look before comparing designs.

## Try it

Run from the project directory with Python 3.10 or newer. No external packages, API keys or network access are required.

    python survey.py demo.json "memory traffic inference"
    python -m unittest -v

On Windows use py in place of python. See [the sample report](example.md). All demo records are fictional test data. They represent no published results.

## Use your own notes

Copy demo.json to notes.json. Use one JSON object per observation in the array. Include source (paper title and DOI or URL), location (page, figure or table) and note (your paraphrase). Add node, precision, workload and measurement as strings when known. Use consistent units and labels. Omit unknown fields. Keep private notes out of commits.

    python survey.py notes.json "SRAM tiling" --limit 3 > review.md

The tool uses TF-IDF cosine similarity over English alphanumeric tokens in the note. Use keywords. It cannot infer synonyms or verify claims. Comparison checks use case-insensitive label matching across returned notes. Even identical labels can hide different power boundaries or operating points.

## Research roadmap

- Build a small, human-checked benchmark with paper links and page references.
- Compare keyword retrieval against embeddings using recall at five results.
- Add PDF ingestion and check extracted tables against source pages.
- Evaluate generated summaries for unsupported claims before enabling them.

Contributions are welcome. Include a minimal example and expected result for any retrieval or metadata issue. Only share notes you have permission to publish.
