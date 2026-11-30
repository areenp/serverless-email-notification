# Serverless Email Notification System

An event-driven serverless email notification application deployed on AWS (`ap-south-1`).

## Architecture Flow
`Amazon S3 (Static Website)` → `Amazon API Gateway (REST API /prod/send)` → `RestAPI Lambda` → `AWS Step Functions (EmailNotificationMachine)` → `Email Lambda` → `Amazon SES`

## Tech Stack & AWS Services
- **Frontend:** HTML, CSS, JavaScript (`index.html`) hosted on Amazon S3
- **API Layer:** Amazon API Gateway (`EmailNotificationAPI`) with `POST` method on `/send` and CORS enabled
- **Compute:** AWS Lambda (`RestAPI` and `Email` functions)
- **Workflow Orchestration:** AWS Step Functions (`EmailNotificationMachine`)
- **Email Delivery:** Amazon SES

## Project Structure
- `index.html` — Frontend form that sends notification requests to the API endpoint
- `rest_api.py` — Lambda function that triggers the Step Functions workflow
- `email_sender.py` — Lambda function that sends emails via Amazon SES
- `state_machine.json` — Step Functions state machine definition
- `README.md` — Project overview and setup documentation

## Deployment Summary
1. Verified sender/recipient identities in Amazon SES.
2. Created `Email` and `RestAPI` Lambda functions.
3. Built `EmailNotificationMachine` in AWS Step Functions.
4. Configured API Gateway `/send` resource, `POST` method, CORS, and deployed to `prod`.
5. Enabled S3 static website hosting on `areen-email-notify-2026`, added a public read bucket policy, and uploaded `index.html`.