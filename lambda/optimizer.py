import os
import json
import boto3
from datetime import datetime, timedelta, timezone

cloudwatch = boto3.client("cloudwatch", region_name="ap-south-1")
sns = boto3.client("sns", region_name="ap-south-1")

def lambda_handler(event, context):
    instance_id = event.get("instance_id") or os.environ.get("EC2_INSTANCE_ID")

    if not instance_id:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "EC2 instance ID is required"})
        }

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(hours=1)

    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[
            {"Name": "InstanceId", "Value": instance_id}
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=300,
        Statistics=["Average"]
    )

    datapoints = response.get("Datapoints", [])

    if not datapoints:
        recommendation = "No CPU metrics found. Check the instance ID and monitoring data."
        average_cpu = None
    else:
        average_cpu = sum(point["Average"] for point in datapoints) / len(datapoints)

        if average_cpu < 20:
            recommendation = "Potential underutilization. Review whether a smaller instance type is suitable."
        elif average_cpu > 80:
            recommendation = "High CPU utilization. Review workload requirements and scaling options."
        else:
            recommendation = "CPU utilization is within the configured range."

    result = {
        "instance_id": instance_id,
        "average_cpu_percent": round(average_cpu, 2) if average_cpu is not None else None,
        "recommendation": recommendation
    }

    topic_arn = os.environ.get("SNS_TOPIC_ARN")
    if topic_arn:
        sns.publish(
            TopicArn=topic_arn,
            Subject="AWS Resource Optimization Report",
            Message=json.dumps(result, indent=2)
        )

    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }
