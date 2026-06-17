from flask import Flask, render_template

from database import (
    DATABASE_FILE,
    get_alerts,
    get_alerts_by_ip,
    get_events_by_type,
    get_table_counts,
    get_top_failed_login_ips,
    initialize_database,
)


app = Flask(__name__)


@app.route("/")
def dashboard():
    initialize_database(DATABASE_FILE)

    total_events, total_alerts = get_table_counts(DATABASE_FILE)
    top_failed_ips = get_top_failed_login_ips(database_file=DATABASE_FILE)
    alerts = get_alerts(DATABASE_FILE)
    events_by_type = get_events_by_type(DATABASE_FILE)
    alerts_by_ip = get_alerts_by_ip(DATABASE_FILE)

    return render_template(
        "dashboard.html",
        total_events=total_events,
        total_alerts=total_alerts,
        top_failed_ips=top_failed_ips,
        alerts=alerts,
        chart_failed_ips={
            "labels": [item["ip"] for item in top_failed_ips],
            "values": [item["failed_attempts"] for item in top_failed_ips],
        },
        chart_events_by_type={
            "labels": [item["event"] for item in events_by_type],
            "values": [item["total"] for item in events_by_type],
        },
        chart_alerts_by_ip={
            "labels": [item["ip"] for item in alerts_by_ip],
            "values": [item["total"] for item in alerts_by_ip],
        },
    )


if __name__ == "__main__":
    app.run(debug=False)
