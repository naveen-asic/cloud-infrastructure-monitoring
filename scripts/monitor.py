import psutil
import socket
from datetime import datetime


def collect_metrics():
    return {
        "hostname": socket.gethostname(),
        "timestamp": datetime.now().astimezone().isoformat(),
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent
    }


def main():
    metrics = collect_metrics()

    print("=" * 45)
    print("CLOUD INFRASTRUCTURE MONITORING")
    print("=" * 45)

    print(f"Hostname     : {metrics['hostname']}")
    print(f"Timestamp    : {metrics['timestamp']}")
    print(f"CPU Usage    : {metrics['cpu']}%")
    print(f"Memory Usage : {metrics['memory']}%")
    print(f"Disk Usage   : {metrics['disk']}%")

    print("=" * 45)


if __name__ == "__main__":
    main()
