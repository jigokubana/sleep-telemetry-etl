-- Synthetic starting dataset for user 1.

BEGIN;

CREATE TABLE sleep_sessions (
    start_at TEXT NOT NULL,
    end_at TEXT,
    wake_state INTEGER,
    user_id INTEGER NOT NULL DEFAULT 1
);

CREATE UNIQUE INDEX ux_sleep_user_start ON sleep_sessions(user_id, start_at);

INSERT INTO sleep_sessions VALUES ('2026-12-17T23:00:00', '2026-12-18T07:00:00', 4, 1);

INSERT INTO sleep_sessions VALUES ('2026-12-18T23:30:00', '2026-12-19T07:00:00', NULL, 1);

INSERT INTO sleep_sessions VALUES ('2026-12-19T14:00:00', '2026-12-19T15:00:00', 3, 1);

INSERT INTO sleep_sessions VALUES ('2026-12-20T23:15:00', '2026-12-21T07:15:00', 5, 1);

CREATE TABLE focus_sessions (
    start_at TEXT NOT NULL,
    end_at TEXT NOT NULL,
    duration INTEGER NOT NULL,
    distractions INTEGER,
    user_id INTEGER NOT NULL DEFAULT 1
);

CREATE UNIQUE INDEX ux_focus_user_start ON focus_sessions(user_id, start_at);

INSERT INTO focus_sessions VALUES ('2026-12-18T09:00:00', '2026-12-18T10:00:00', 3000, 1, 1);

INSERT INTO focus_sessions VALUES ('2026-12-18T14:00:00', '2026-12-18T16:00:00', 6600, 3, 1);

INSERT INTO focus_sessions VALUES ('2026-12-19T23:00:00', '2026-12-20T01:00:00', 7200, NULL, 1);

INSERT INTO focus_sessions VALUES ('2026-12-20T10:00:00', '2026-12-20T11:00:00', 3600, 0, 1);

COMMIT;
