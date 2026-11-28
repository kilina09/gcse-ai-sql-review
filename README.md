# Reviewing AI-generated SQL on GCSE English Language Data

AI assistants now write most analytical SQL. The analyst reads it and checks that it measures the right thing.

This repository shows one review on synthetic 1:1 tutoring records for AQA GCSE English Language (8700), Paper 1 and Paper 2, questions 2–4.
The AI-generated query names the wrong weakest question. The reviewed query finds Paper 1 Q3 (structure) at 7% Level 4.

Every error is a domain error: question keys, mark schemes, the unit of analysis, model answers stored beside student work.

## Contents

| File | Purpose |
|---|---|
| `data/build_db.py` | Builds `gcse.db` (SQLite, synthetic, coded students, no personal data) |
| `sql/01_ai_generated.sql` | Query as returned by the assistant |
| `sql/03_ai_with_schema.sql` | Test 2: query returned when the prompt included the schema |
| `sql/02_reviewed.sql` | Corrected query, each fix tagged F1–F4 |
| `metrics.yml` | Definitions: question key, Level 4 answer, Level 4 share |
| `REVIEW.md` | Findings, their effect, and how each was found |
| `compare.py` | Runs all three queries and the diagnostics |

## Run

```bash
python data/build_db.py
python compare.py
```

Python 3.9+ only, no extra packages.

## Skills shown

- Reading SQL for semantic errors
- Applying exam mark-scheme logic to data
- Choosing the unit of analysis (student, not attempt)
- Recording metric definitions as a versioned file
