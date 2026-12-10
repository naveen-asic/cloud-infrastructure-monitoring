import socket
import requests

from alerts import collect_metrics, check_thresholds
from incident_client import create_incident, API_URL


def process_alerts(alerts):
    if not alerts:
        print("No incidents required.")
        return

    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()
        incidents = response.json()

    except requests.exceptions.RequestException as error:
        print(f"Unable to retrieve incidents: {error}")
        return

    hostname = socket.gethostname()

    for alert in alerts:
        resource = alert.split(":")[0]
        level = alert.rsplit(" - ", 1)[-1]

        severity = "Critical" if level == "CRITICAL" else "High"

        title = f"[AUTO] {hostname} - {resource} - {level}"

        duplicate = any(
            item["title"] == title
            and item["status"] != "Resolved"
            for item in incidents
        )

        if duplicate:
            print(f"Duplicate prevented: {title}")
            continue

        result = create_incident(title, severity)

        if result:
            incidents.append({
                "title": title,
                "status": "Open"
            })


if __name__ == "__main__":
    print("AUTOMATED INCIDENT MANAGEMENT")
    metrics = collect_metrics()
    alerts = check_thresholds(metrics)
    process_alerts(alerts)
