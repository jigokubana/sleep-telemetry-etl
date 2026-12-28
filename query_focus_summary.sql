SELECT user_id, COUNT(*) AS session_count, SUM(duration) AS total_seconds, AVG(duration) AS avg_seconds, MAX(duration) AS max_seconds, COALESCE(SUM(distractions), 0) AS total_distractions FROM focus_sessions
GROUP BY user_id
ORDER BY SUM(duration) DESC, user_id ASC
