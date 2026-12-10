
import boto3
from datetime import datetime, timedelta, timezone

REGION = "ap-southeast-2"

cloudwatch = boto3.client(
    "cloudwatch",
    region_name=REGION
)

response = cloudwatch.list_metrics(
    Namespace="AWS/EC2",
    MetricName="CPUUtilization"
)

print("=== EC2 CPU PERFORMANCE MONITORING ===")

end_time = datetime.now(timezone.utc)
start_time = end_time - timedelta(hours=24)

for metric in response["Metrics"]:

    result = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=metric["Dimensions"],
        StartTime=start_time,
        EndTime=end_time,
        Period=3600,
        Statistics=["Average", "Maximum"]
    )

    datapoints = sorted(
        result["Datapoints"],
        key=lambda x: x["Timestamp"]
    )

    if not datapoints:
        print("No CPU data available in the last 24 hours.")
        continue

    for point in datapoints:
        print(
            f"Time: {point['Timestamp']} | "
            f"Average CPU: {point['Average']:.2f}% | "
            f"Maximum CPU: {point['Maximum']:.2f}%"
        )
