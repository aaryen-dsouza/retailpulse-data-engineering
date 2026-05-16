import os
from datetime import datetime

from google.cloud import storage

from src.config import GCS_BUCKET_NAME, LOCAL_DATA_PATH, GCP_PROJECT_ID


def get_table_name_from_file(file_name):
    if file_name.startswith("order_items"):
        return "order_items"

    return file_name.split("_")[0]


def upload_file_to_gcs(bucket_name, local_file_path, destination_blob_name):
    storage_client = storage.Client(project=GCP_PROJECT_ID)
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(destination_blob_name)

    blob.upload_from_filename(local_file_path)

    print(f"Uploaded {local_file_path} to gs://{bucket_name}/{destination_blob_name}")


def upload_local_data():
    today = datetime.today()
    year = today.strftime("%Y")
    month = today.strftime("%m")
    day = today.strftime("%d")

    if not os.path.exists(LOCAL_DATA_PATH):
        raise FileNotFoundError(
            f"Local data folder not found: {LOCAL_DATA_PATH}. "
            "Run python -m src.generate_data first."
        )

    for file_name in os.listdir(LOCAL_DATA_PATH):
        if file_name.endswith(".csv"):
            table_name = get_table_name_from_file(file_name)

            local_file_path = os.path.join(LOCAL_DATA_PATH, file_name)

            destination_blob_name = (
                f"raw/{table_name}/year={year}/month={month}/day={day}/{file_name}"
            )

            upload_file_to_gcs(
                bucket_name=GCS_BUCKET_NAME,
                local_file_path=local_file_path,
                destination_blob_name=destination_blob_name
            )

    print("All files uploaded to GCS successfully.")


if __name__ == "__main__":
    upload_local_data()