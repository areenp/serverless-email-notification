import json
import boto3

sfn = boto3.client("stepfunctions")

STATE_MACHINE_ARN = "arn:aws:states:ap-south-1:062230203089:stateMachine:EmailNotificationMachine"


def lambda_handler(event, context):
    body = event.get("body", event)
    if isinstance(body, str):
        body = json.loads(body)

    payload = {
        "destinationEmail": body["destinationEmail"],
        "message": body["message"],
    }

    sfn.start_execution(
        stateMachineArn=STATE_MACHINE_ARN,
        input=json.dumps(payload),
    )

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps({"status": "Email notification workflow started"}),
    }