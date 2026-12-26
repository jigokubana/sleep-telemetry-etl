import json
import sqlite3
import datetime


def import_json(filename: str) -> None:
    with open(filename, "r", newline="", encoding="utf-8") as file:
        try:
            data = json.load(file)
            if not data:
                print('Invalid JSON export.')
                return
            if not isinstance(data, dict):
                print('Invalid JSON export. Data != dict')
                return
            user = data.get("user")
            if not isinstance(user, dict):
                print('Invalid JSON export. User is not a dict.')
                return
            user_id = user.get("user_id")
            if not user_id:
                print('Invalid JSON export. No user id.')
                return
            if type(user_id) is not int:
                print('Invalid user id format.')
                return
            username = user.get("name")
            if not username:
                print('Invalid JSON export. No username.')
                return
            if not isinstance(username, str):
                print('Invalid username format.')
                return
            sessions = data.get("sessions")
            if not isinstance(sessions, dict):
                print('Invalid JSON export. Sessions != dict')
                return
            if not sessions:
                print('Invalid JSON export. No sessions.')
                return
            sleep_sessions = sessions.get("sleep")
            if not sleep_sessions:
                print('Invalid JSON export. No sleep sessions.')
                return
            if not isinstance(sleep_sessions, list):
                print('Invalid JSON export. Sleep sessions != list')
                return
            focus_sessions = sessions.get("focus")
            if not focus_sessions:
                print('Invalid JSON export. No focus sessions.')
                return
            if not isinstance(focus_sessions, list):
                print('Invalid JSON export. Focus sessions != list.')
                return
            try:
                connection = sqlite3.connect("telemetry.db")
            except sqlite3.Error as error:
                print(error)
                return
            already_exists: list[dict[str, object]] = []
            invalid_sleep_sessions: int = 0
            for session in sleep_sessions:
                if not isinstance(session, dict):
                    invalid_sleep_sessions += 1
                    continue
                try:
                    if session in already_exists:
                        continue
                    start_at = session.get("start_at")
                    start_dt = datetime.datetime.fromisoformat(start_at)
                    start_dt.isoformat(timespec="seconds")
                    if start_at != start_dt.isoformat(timespec="seconds"):
                        invalid_sleep_sessions += 1
                        continue
                    end_at = session.get("end_at")
                    end_dt = datetime.datetime.fromisoformat(end_at)
                    end_dt.isoformat(timespec="seconds")
                    if end_at != end_dt.isoformat(timespec="seconds"):
                        invalid_sleep_sessions += 1
                        continue
                    if end_dt <= start_dt:
                        invalid_sleep_sessions += 1
                        continue
                    wake_state = session.get("wake_state")
                    if wake_state is not None:
                        if type(wake_state) is not int:
                            invalid_sleep_sessions += 1
                            continue
                        if not 1 <= wake_state <= 5:
                            invalid_sleep_sessions += 1
                            continue
                    connection.execute("""
                        INSERT INTO sleep_sessions (
                        start_at,
                        end_at,
                        wake_state,
                        user_id
                        )
                        VALUES (?, ?, ?, ?)
                        ON CONFLICT (start_at, user_id) DO NOTHING
                    """, (start_at, end_at, wake_state, user_id))
                    connection.commit()
                    already_exists.append(session)
                except (ValueError, TypeError):
                    invalid_sleep_sessions += 1
                    continue
            invalid_focus_sessions: int = 0
            for session in focus_sessions:
                if not isinstance(session, dict):
                    invalid_focus_sessions += 1
                    continue
                try:
                    if session in already_exists:
                        continue
                    start_at = session.get("start_at")
                    start_dt = datetime.datetime.fromisoformat(start_at)
                    start_dt.isoformat(timespec="seconds")
                    if start_at != start_dt.isoformat(timespec="seconds"):
                        invalid_focus_sessions += 1
                        continue
                    end_at = session.get("end_at")
                    end_dt = datetime.datetime.fromisoformat(end_at)
                    end_dt.isoformat(timespec="seconds")
                    if end_at != end_dt.isoformat(timespec="seconds"):
                        invalid_focus_sessions += 1
                        continue
                    if end_dt <= start_dt:
                        invalid_focus_sessions += 1
                        continue
                    duration = session.get("duration")
                    if type(duration) is not int:
                        invalid_focus_sessions += 1
                        continue
                    if not 0 <= duration <= (end_dt - start_dt).total_seconds():
                        invalid_focus_sessions += 1
                        continue
                    distractions = session.get("distractions")
                    if distractions is not None:
                        if type(distractions) is not int:
                            invalid_focus_sessions += 1
                            continue
                        if not 0 <= distractions:
                            invalid_focus_sessions += 1
                            continue
                    connection.execute("""
                        INSERT INTO focus_sessions (
                        start_at,
                        end_at,
                        duration,
                        distractions,
                        user_id
                        )
                        VALUES (?, ?, ?, ?, ?)
                        ON CONFLICT (start_at, user_id) DO NOTHING
                    """, (
                        start_at,
                        end_at,
                        duration,
                        distractions,
                        user_id,
                    ))
                    connection.commit()
                    already_exists.append(session)
                except (ValueError, TypeError):
                    invalid_focus_sessions += 1
                    continue
            connection.close()
        except json.JSONDecodeError:
            print('Invalid JSON structure. json.JSONDecodeError')
            return
    invalid_count: int = invalid_sleep_sessions + invalid_focus_sessions
    print(invalid_sleep_sessions)
    print(invalid_focus_sessions)
    print(invalid_count)


def report_writer() -> None:
    with open("query.sql", "r", newline="", encoding="utf-8") as file:
        query = file.read()
        connection = sqlite3.connect("telemetry.db")
        connection.row_factory = sqlite3.Row
        cursor = connection.execute(query)
        report_list: list[dict] = []
        for row in cursor:
            report_list.append(dict(row))
        with open("report.json", "w", newline="", encoding="utf-8") as file:
            json.dump(report_list, file, indent=2)


if __name__ == "__main__":
    import_json(input())
    report_writer()
