SELECT user_id, date(end_at) AS date, COUNT(*) AS sessions, SUM(strftime('%s', end_at) - strftime('%s', start_at)) AS duration FROM sleep_sessions
GROUP BY user_id, date(end_at)
