import json
from typing import Any
from google.cloud import storage

_storage_client = storage.Client()

def write_json_to_gcs(
    bucket: str,
    file_name: str,
    data: dict[str, Any] | list[Any]
) -> str:
    bucket = _storage_client.get_bucket(bucket)
    blob = bucket.blob(file_name)
    blob.upload_from_string(json.dumps(data), content_type="application/json")
    return f"Successfully wrote data to gs://{bucket.name}/{file_name}"
