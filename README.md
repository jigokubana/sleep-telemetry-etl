# Sleep Telemetry ETL

A Python and SQLite data engineering project that imports synthetic sleep and focus-session exports into a shared database and generates daily analytics for multiple users.

## Pipeline

```text
JSON exports -> validation -> SQLite -> SQL aggregation -> JSON report
```

- Validate timestamps, session durations, user metadata and optional ratings.
- Preserve existing records and associate incoming sessions with the correct user.
- Prevent duplicate sessions using unique indexes on `(user_id, start_at)` within each session table.
- Count rejected records and handle malformed JSON.
- Aggregate sleep and focus statistics by user and session end date with SQL. Days with only one activity remain in the report.

## Requirements

Python 3 with SQLite 3.39 or newer (the report uses `FULL OUTER JOIN`). Tested with Python 3.15 and SQLite 3.53.1. The pipeline uses Python's standard library.

Check your SQLite version:

```sh
python -c "import sqlite3; print(sqlite3.sqlite_version)"
```

## Run the project

Run the following commands from the repository root in a fresh clone.

```sh
git clone https://github.com/jigokubana/sleep-telemetry-etl.git
cd sleep-telemetry-etl
python -c "import sqlite3; from pathlib import Path; db = sqlite3.connect('telemetry.db'); db.executescript(Path('seed.sql').read_text(encoding='utf-8')); db.close()"
```

The initialization creates the two session tables, their unique indexes and eight synthetic starting records for user 1. Initialize once per fresh database.

Run the importer and enter the filename when prompted:

```sh
python "import json.py"
```

Enter `export_01.json`. Run the same command again and enter `export_02.json`.

Each run imports the selected file and rebuilds `report.json` from SQLite. The three numbers printed by the importer are the invalid sleep count, invalid focus count and total invalid count.

## Expected results

| Step | Sleep rows | Focus rows | Invalid records |
| --- | ---: | ---: | ---: |
| Initialization | 4 | 4 | — |
| First export | 6 | 7 | 4 |
| Second export | 7 | 8 | 2 |
| Reimport either export | 7 | 8 | Same as original export |

After both exports, the report contains eight daily records. Each record has six fields, as illustrated below.

```json
{
  "user_id": 2,
  "date": "2026-12-18",
  "sleep_count": 1,
  "sleep_seconds": 27000,
  "focus_count": 2,
  "focus_seconds": 8700
}
```

The report is a JSON array, with one entry per user and end date. Durations are expressed in seconds.

## Files

| File | Purpose |
| --- | --- |
| `import json.py` | Input validation, import and report export |
| `seed.sql` | Reproducible starting database |
| `query.sql` | Daily aggregation with CTEs and a full outer join |
| `query_sleep.sql` | Standalone sleep aggregation |
| `export_01.json`, `export_02.json` | Synthetic sample exports |
| `export_broken.json` | Malformed JSON sample |

`telemetry.db` and `report.json` are generated locally.

## Validation

The project was checked against both sample exports, repeated imports, a malformed JSON document and new synthetic records. Additional checks covered missing user metadata, null session entries, missing end timestamps and timestamps without seconds.

The expected 15 session records and eight original records were verified, and the report was compared against an independent calculation. The implementation is a learning project developed by the author with AI-assisted review and guidance.
