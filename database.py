import sqlite3
from datetime import datetime


DATABASE_FILE = "cyber_logs.db"


def get_connection(database_file=DATABASE_FILE):
    connection = sqlite3.connect(database_file)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database(database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                time TEXT NOT NULL,
                event TEXT NOT NULL,
                user TEXT NOT NULL,
                ip TEXT NOT NULL,
                source_file TEXT NOT NULL,
                line_number INTEGER NOT NULL,
                UNIQUE (
                    date,
                    time,
                    event,
                    user,
                    ip,
                    source_file,
                    line_number
                )
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip TEXT NOT NULL,
                attempts INTEGER NOT NULL,
                users TEXT NOT NULL,
                threshold INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE (
                    ip,
                    attempts,
                    users,
                    threshold
                )
            )
            """
        )


def reset_database(database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        cursor.execute("DROP TABLE IF EXISTS alerts")
        cursor.execute("DROP TABLE IF EXISTS events")

    initialize_database(database_file)


def save_events(log_entries, database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        cursor.executemany(
            """
            INSERT OR IGNORE INTO events (
                date,
                time,
                event,
                user,
                ip,
                source_file,
                line_number
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    entry.date,
                    entry.time,
                    entry.event,
                    entry.user,
                    entry.ip,
                    entry.source_file,
                    entry.line_number,
                )
                for entry in log_entries
            ],
        )


def save_alerts(alerts, threshold, database_file=DATABASE_FILE):
    created_at = datetime.now().isoformat(timespec="seconds")

    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        cursor.executemany(
            """
            INSERT OR IGNORE INTO alerts (
                ip,
                attempts,
                users,
                threshold,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (
                    alert["ip"],
                    alert["attempts"],
                    ", ".join(alert["users"]),
                    threshold,
                    created_at,
                )
                for alert in alerts
            ],
        )


def get_table_counts(database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        event_count = cursor.execute("SELECT COUNT(*) FROM events").fetchone()[0]
        alert_count = cursor.execute("SELECT COUNT(*) FROM alerts").fetchone()[0]

    return event_count, alert_count


def get_top_failed_login_ips(limit=5, database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        rows = cursor.execute(
            """
            SELECT ip, COUNT(*) AS failed_attempts
            FROM events
            WHERE event = 'LOGIN_FAILED'
            GROUP BY ip
            ORDER BY failed_attempts DESC, ip ASC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [dict(row) for row in rows]


def get_alerts(database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        rows = cursor.execute(
            """
            SELECT ip, attempts, users, threshold, created_at
            FROM alerts
            ORDER BY attempts DESC, created_at DESC
            """
        ).fetchall()

    return [dict(row) for row in rows]


def get_events_by_type(database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        rows = cursor.execute(
            """
            SELECT event, COUNT(*) AS total
            FROM events
            GROUP BY event
            ORDER BY total DESC, event ASC
            """
        ).fetchall()

    return [dict(row) for row in rows]


def get_alerts_by_ip(database_file=DATABASE_FILE):
    with get_connection(database_file) as connection:
        cursor = connection.cursor()
        rows = cursor.execute(
            """
            SELECT ip, COUNT(*) AS total
            FROM alerts
            GROUP BY ip
            ORDER BY total DESC, ip ASC
            """
        ).fetchall()

    return [dict(row) for row in rows]
