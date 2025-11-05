import boto3, json

def lambda_handler(event, context):
    body = event.get("body")
    if isinstance(body, str):
        body = json.loads(body)
    bucket_name = body.get("bucket")
    directory   = body.get("directorio")
    if not bucket_name or not directory:
        return {
            "statusCode": 400,
            "message": "Se requieren 'bucket' y 'directorio'."
        }

    s3  = boto3.client("s3")
    key = directory.strip('/') + '/'
    s3.put_object(Bucket=bucket_name, Key=key, Body=b'')

    return {
        "statusCode": 200,
        "bucket": bucket_name,
        "directorio": directory,
        "message": "Directorio creado exitosamente"
    }
