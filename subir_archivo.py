import boto3, json, base64

def lambda_handler(event, context):
    body = event.get("body")
    if isinstance(body, str):
        body = json.loads(body)
    bucket_name = body.get("bucket")
    file_name   = body.get("file_name")
    file_content= body.get("file_content")
    directory   = body.get("directorio", "")
    if not bucket_name or not file_name or not file_content:
        return {
            "statusCode": 400,
            "message": "Se requieren 'bucket', 'file_name' y 'file_content'."
        }

    try:
        data = base64.b64decode(file_content)
    except Exception:
        return {
            "statusCode": 400,
            "message": "file_content debe estar codificado en base64"
        }

    key = file_name if not directory else f"{directory.strip('/')}/{file_name}"
    s3 = boto3.client("s3")
    s3.put_object(Bucket=bucket_name, Key=key, Body=data)

    return {
        "statusCode": 200,
        "bucket": bucket_name,
        "key": key,
        "message": "Archivo subido exitosamente"
    }