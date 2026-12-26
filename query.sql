WITH sleep AS (
    SELECT user_id, date(end_at) AS date, COUNT(*) AS sessions, SUM(strftime('%s', end_at) - strftime('%s', start_at)) AS duration FROM sleep_sessions
GROUP BY user_id, date(end_at)
),
focus AS (
    SELECT user_id, date(end_at) AS date, COUNT(*) AS sessions, SUM(duration) AS duration FROM focus_sessions
GROUP BY user_id, date(end_at)
)
SELECT
    COALESCE(sleep.user_id, focus.user_id) AS user_id,
    COALESCE(sleep.date, focus.date) AS date,
    COALESCE(sleep.sessions, 0) AS sleep_count,
    COALESCE(sleep.duration, 0) AS sleep_seconds,
    COALESCE(focus.sessions, 0) AS focus_count,
    COALESCE(focus.duration, 0) AS focus_seconds
FROM sleep
FULL OUTER JOIN focus
ON sleep.user_id = focus.user_id
AND sleep.date = focus.date;
