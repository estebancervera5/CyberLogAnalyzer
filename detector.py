from collections import Counter, defaultdict


def detect_brute_force(log_entries, threshold=5):
    failed_logins_by_ip = Counter()
    users_by_ip = defaultdict(set)

    for entry in log_entries:
        if entry.event == "LOGIN_FAILED":
            failed_logins_by_ip[entry.ip] += 1
            users_by_ip[entry.ip].add(entry.user)

    alerts = []
    for ip, attempts in failed_logins_by_ip.items():
        if attempts >= threshold:
            alerts.append(
                {
                    "ip": ip,
                    "attempts": attempts,
                    "users": sorted(users_by_ip[ip]),
                }
            )

    return sorted(alerts, key=lambda alert: alert["attempts"], reverse=True)
