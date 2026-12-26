# Sleep Telemetry ETL

A Python and SQLite data engineering project that imports synthetic sleep and focus-session exports into a shared database and prepares daily analytics for multiple users.

## Pipeline

```text
JSON exports -> validation -> SQLite -> SQL aggregation -> JSON report
```

## Features

- Validate timestamps, session durations, and optional ratings.
- Preserve existing records and associate incoming sessions with the correct user.
- Prevent duplicate sessions using unique indexes on user ID and start time.
- Report rejected records and handle malformed JSON.
- Aggregate sleep and focus statistics by user and calendar date.

## Technology

Python, SQLite, SQL, JSON and Git.

## Validation

The two sample exports have been checked against the expected database contents: 7 sleep sessions and 8 focus sessions, including the 8 original records. Repeated imports produced no duplicates. The daily aggregation query returned the expected 8 rows.

## Project status

The importer and aggregation query have been tested on the sample data. The final JSON report integration and end-to-end acceptance checks are in progress. Source code and synthetic fixtures will be published after these checks.
