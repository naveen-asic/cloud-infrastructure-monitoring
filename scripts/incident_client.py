import os
import requests

API_URL = os.getenv(
    "INCIDENT_API_URL",
    "http://localhost:5000/incidents"
)


def create_incident(title, severity):
    payload = {
        "title": title,
        "severity": severity
    }

    try:
        response = requests.post(
            API_URL,
            json=payload,
            timeout=5
        )

        response.raise_for_status()

        result = response.json()
        print("Incident created successfully")
        print(result)
        return result

    except requests.exceptions.RequestException as error:
        print(f"Incident creation failed: {error}")
        return None


if __name__ == "__main__":
    create_incident(
        "[TEST] CPU utilization exceeded threshold",
        "Critical"
    )
