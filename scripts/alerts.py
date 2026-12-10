from monitor import collect_metrics
import logging
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "monitoring.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

THRESHOLDS = {
    "cpu": (70, 90),
    "memory": (75, 90),
    "disk": (80, 95)
}


def check_thresholds(metrics):
    alerts = []

    for resource, (warning, critical) in THRESHOLDS.items():
        value = metrics[resource]

        if value >= critical:
            level = "CRITICAL"
        elif value >= warning:
            level = "WARNING"
        else:
            level = "NORMAL"

        message = f"{resource.upper()}: {value}% - {level}"
        print(message)

        if level == "CRITICAL":
            logging.critical(message)
            alerts.append(message)
        elif level == "WARNING":
            logging.warning(message)
            alerts.append(message)
        else:
            logging.info(message)

    return alerts


if __name__ == "__main__":
    print("INFRASTRUCTURE HEALTH CHECK")
    metrics = collect_metrics()
    alerts = check_thresholds(metrics)

    if not alerts:
        print("All systems operating normally.")
    else:
        print(f"Total alerts: {len(alerts)}")
