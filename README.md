# Cloud Resource Optimization Using AWS

## Project Overview
Cloud Resource Optimization Using AWS is a cloud-focused project designed to help organizations monitor AWS resource utilization, identify potential wastage, track cloud spending, and receive cost alerts.

## Problem Statement
Organizations may spend more on cloud infrastructure due to underutilized resources, limited cost visibility, and lack of regular monitoring.

## Proposed Solution
This project uses AWS monitoring and cost management services to:
- Monitor EC2 resource utilization.
- Track AWS cloud spending.
- Identify potentially underutilized resources.
- Generate optimization recommendations.
- Send email notifications when budget thresholds are reached.

## AWS Services
- Amazon EC2
- Amazon CloudWatch
- AWS Cost Explorer
- AWS Budgets
- AWS Lambda
- Amazon SNS
- AWS IAM
- Amazon S3 (optional, for reports)

## Architecture
EC2 Resources → CloudWatch Monitoring
                         ↓
              Lambda Analysis
                         ↓
           Optimization Recommendations
                         ↓
                SNS Notifications

AWS Cost Explorer and AWS Budgets provide cost visibility and budget alerts.

## Project Scope
- Cloud-focused implementation.
- Automated monitoring and recommendations.
- Budget alerts and cost analysis.
- No automatic deletion of AWS resources.

## Project Status
🚧 Initial setup completed. Implementation in progress.

## Author
Rutuja Gophane
