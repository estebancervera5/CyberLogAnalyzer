import sys

from database import (
    DATABASE_FILE,
    get_table_counts,
    initialize_database,
    reset_database,
    save_alerts,
    save_events,
)
from detector import detect_brute_force
from parser import parse_logs_folder


LOGS_FOLDER = "logs"
BRUTE_FORCE_THRESHOLD = 5


def print_summary(entries, invalid_lines, alerts, database_counts):
    print("=== CyberLogAnalyzer ===")
    print(f"Eventos parseados: {len(entries)}")
    print(f"Eventos guardados en SQLite: {database_counts[0]}")
    print(f"Alertas guardadas en SQLite: {database_counts[1]}")
    print(f"Archivos con lineas invalidas: {len(invalid_lines)}")
    print()

    if invalid_lines:
        print("Lineas ignoradas por formato invalido:")
        for file_name, lines in invalid_lines.items():
            for line_number, content in lines:
                print(f"  - {file_name}:{line_number} -> {content}")
        print()

    if not alerts:
        print("No se detectaron posibles ataques de fuerza bruta.")
        return

    print("Posibles ataques de fuerza bruta detectados:")
    for alert in alerts:
        users = ", ".join(alert["users"])
        print(
            f"  - IP {alert['ip']} tuvo {alert['attempts']} LOGIN_FAILED "
            f"contra usuario(s): {users}"
        )


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "reset-db":
        reset_database(DATABASE_FILE)
        print(f"Base de datos reiniciada: {DATABASE_FILE}")
        return

    initialize_database(DATABASE_FILE)

    entries, invalid_lines = parse_logs_folder(LOGS_FOLDER)
    alerts = detect_brute_force(entries, threshold=BRUTE_FORCE_THRESHOLD)

    save_events(entries, DATABASE_FILE)
    save_alerts(alerts, BRUTE_FORCE_THRESHOLD, DATABASE_FILE)

    database_counts = get_table_counts(DATABASE_FILE)
    print_summary(entries, invalid_lines, alerts, database_counts)


if __name__ == "__main__":
    main()
