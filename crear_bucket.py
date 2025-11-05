import boto3, json

def lambda_handler(event, context):
    body = event.get("body")
    if isinstance(body, str):
        body = json.loads(body)
    bucket_name = body.get("bucket_name") or body.get("bucket")
    if not bucket_name:
        return {
            "statusCode": 400,
            "message": "Se requiere 'bucket_name' o 'bucket'."
        }

    s3 = boto3.client("s3")
    try:
        s3.create_bucket(Bucket=bucket_name)
        mensaje = "Bucket creado satisfactoriamente"
    except s3.exceptions.BucketAlreadyOwnedByYou:
        mensaje = "El bucket ya existe"

    return {
        "statusCode": 200,
        "bucket": bucket_name,
        "message": mensaje
    }
