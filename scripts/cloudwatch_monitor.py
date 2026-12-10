
import boto3
from botocore.exceptions import BotoCoreError, ClientError

REGION = "ap-southeast-2"

def fetch_cloudwatch_metrics():
    try:
        cloudwatch = boto3.client(
            "cloudwatch",
            region_name=REGION
        )

        response = cloudwatch.list_metrics(
            Namespace="AWS/EC2"
        )

        print("=== AWS CLOUDWATCH MONITORING ===")
        print(f"Region: {REGION}")
        print("Connection: SUCCESS")
        print(f"Metrics retrieved: {len(response['Metrics'])}")

        for metric in response["Metrics"]:
            print(f"Metric: {metric['MetricName']}")

    except (BotoCoreError, ClientError) as error:
        print(f"CloudWatch error: {error}")
        raise SystemExit(1)

if __name__ == "__main__":
    fetch_cloudwatch_metrics()
