import boto3

ses = boto3.client('ses')

def lambda_handler(event, context):
    ses.send_email(
        Source='areenn3012@gmail.com',
        Destination={
            'ToAddresses': [event['destinationEmail']]
        },
        Message={
            'Subject': {'Data': 'Serverless Messaging Portal'},
            'Body': {
                'Text': {'Data': event['message']}
            }
        }
    )
    return "Email sent!"
