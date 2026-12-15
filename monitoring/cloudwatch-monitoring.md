\# AWS CloudWatch Monitoring



\## Overview

Amazon CloudWatch is used to monitor EC2 resource utilization in this project.



\## Monitoring Metrics

\- EC2 CPUUtilization

\- CPU usage trends

\- Resource utilization over time



\## CloudWatch Dashboard

Dashboard Name: CloudResourceOptimization-Dashboard



The dashboard provides a visual overview of EC2 monitoring metrics.



\## CloudWatch Alarm

An alarm is configured to monitor CPU utilization against a defined threshold.



\## Lambda Integration

AWS Lambda retrieves CloudWatch CPU metrics using Boto3 GetMetricStatistics API and analyzes resource utilization.



\## Benefits

\- Identifies potential underutilized resources.

\- Provides resource utilization visibility.

\- Supports cloud optimization decisions.

\- Helps monitor AWS infrastructure.



