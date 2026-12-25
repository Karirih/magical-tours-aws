import json
import os
import uuid
from datetime import datetime, timezone

import boto3

table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])


def lambda_handler(event, context):
    body = event.get("body") or "{}"
    if isinstance(body, str):
        body = json.loads(body)

    name = str(body.get("name", "")).strip()
    email = str(body.get("email", "")).strip()
    subject = str(body.get("subject", "")).strip()
    message = str(body.get("message", "")).strip()

    if not name or not email or not message:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": "Name, email and message are required."}),
        }

    table.put_item(
        Item={
            "enquiryId": str(uuid.uuid4()),
            "name": name,
            "email": email,
            "subject": subject,
            "message": message,
            "createdAt": datetime.now(timezone.utc).isoformat(),
        }
    )

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"message": "Thank you, your enquiry was received."}),
    }
