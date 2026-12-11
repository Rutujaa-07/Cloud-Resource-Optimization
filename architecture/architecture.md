# AWS Cloud Resource Optimization Architecture

## Objective
Monitor AWS resource utilization and identify potential
cloud resource wastage.

## Architecture Components

1. Amazon EC2
   Provides the cloud compute resource to monitor.

2. Amazon CloudWatch
   Collects EC2 CPU utilization metrics.

3. AWS Lambda
   Analyzes monitoring data and generates optimization
   recommendations.

4. Amazon SNS
   Sends email notifications.

5. AWS Cost Explorer
   Provides account-level cost and usage analysis.

6. AWS Budgets
   Tracks spending against the configured budget.

7. Amazon S3
   Optional storage for generated reports.

## Workflow

EC2 -> CloudWatch -> Lambda -> Recommendations -> SNS

Cost Explorer and AWS Budgets provide cost visibility
and spending alerts.

## Safety
The project generates recommendations only.
It does not automatically stop or delete resources.
