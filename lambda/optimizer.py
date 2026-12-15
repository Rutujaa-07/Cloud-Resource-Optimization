
import os
import json
import boto3
from datetime import datetime, timedelta, timezone

# =====================================
# AWS CONFIGURATION
# =====================================

REGION = "ap-south-1"

AWS_ACCOUNT_ID = "549198690420"

INSTANCE_ID = os.environ["EC2_INSTANCE_ID"]

S3_BUCKET = "cloudoptimizer-reports"

SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]

# =====================================
# AWS CLIENTS
# =====================================

cloudwatch = boto3.client(
    "cloudwatch",
    region_name=REGION
)

sns = boto3.client(
    "sns",
    region_name=REGION
)

s3 = boto3.client(
    "s3",
    region_name=REGION
)

# =====================================
# LAMBDA HANDLER
# =====================================

def lambda_handler(event, context):

    event = event or {}

    instance_id = (
        event.get("instance_id")
        or INSTANCE_ID
    )

    end_time = datetime.now(timezone.utc)

    start_time = end_time - timedelta(hours=1)

    # Get EC2 CPU Metrics
    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[
            {
                "Name": "InstanceId",
                "Value": instance_id
            }
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=300,
        Statistics=["Average"]
    )

    datapoints = response.get("Datapoints", [])

    # Analyze CPU Utilization
    if not datapoints:

        average_cpu = None

        recommendation = (
            "No CPU metrics found. "
            "Check EC2 instance ID and monitoring data."
        )

    else:

        average_cpu = sum(
            point["Average"]
            for point in datapoints
        ) / len(datapoints)

        if average_cpu < 20:

            recommendation = (
                "Potential underutilization. "
                "Review smaller instance options."
            )

        elif average_cpu > 80:

            recommendation = (
                "High CPU utilization. "
                "Review workload and scaling options."
            )

        else:

            recommendation = (
                "CPU utilization is within the configured range."
            )

    # Generate Optimization Report
    result = {
        "project": "Cloud Resource Optimization Using AWS",
        "aws_account_id": AWS_ACCOUNT_ID,
        "region": REGION,
        "instance_id": instance_id,
        "average_cpu_percent": (
            round(average_cpu, 2)
            if average_cpu is not None
            else None
        ),
        "recommendation": recommendation,
        "report_generated_at": end_time.isoformat()
    }

    report_json = json.dumps(result, indent=4)

    # =====================================
    # UPLOAD REPORT TO S3
    # =====================================

    report_key = (
        "reports/cloud-optimization-"
        + end_time.strftime("%Y%m%d-%H%M%S")
        + ".json"
    )

    s3.put_object(
        Bucket=S3_BUCKET,
        Key=report_key,
        Body=report_json.encode("utf-8"),
        ContentType="application/json"
    )

    # =====================================
    # SEND SNS EMAIL NOTIFICATION
    # =====================================

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="AWS Resource Optimization Report",
        Message=report_json
    )

    # =====================================
    # RETURN RESPONSE
    # =====================================

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Optimization report generated successfully",
            "s3_bucket": S3_BUCKET,
            "s3_report_key": report_key,
            "report": result
        })
    }
