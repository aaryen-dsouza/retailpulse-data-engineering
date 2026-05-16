from datetime import datetime

from google.cloud import bigquery

from src.config import (
    GCP_PROJECT_ID,
    GCS_BUCKET_NAME,
    BQ_RAW_DATASET,
    BQ_LOCATION
)


TABLE_CONFIGS = {
    "customers": {
        "table_name": "raw_customers",
        "schema": [
            bigquery.SchemaField("customer_id", "INTEGER"),
            bigquery.SchemaField("first_name", "STRING"),
            bigquery.SchemaField("last_name", "STRING"),
            bigquery.SchemaField("email", "STRING"),
            bigquery.SchemaField("city", "STRING"),
            bigquery.SchemaField("province", "STRING"),
            bigquery.SchemaField("signup_date", "DATE"),
        ],
    },
    "products": {
        "table_name": "raw_products",
        "schema": [
            bigquery.SchemaField("product_id", "INTEGER"),
            bigquery.SchemaField("product_name", "STRING"),
            bigquery.SchemaField("category", "STRING"),
            bigquery.SchemaField("price", "FLOAT"),
        ],
    },
    "orders": {
        "table_name": "raw_orders",
        "schema": [
            bigquery.SchemaField("order_id", "INTEGER"),
            bigquery.SchemaField("customer_id", "INTEGER"),
            bigquery.SchemaField("order_date", "DATE"),
            bigquery.SchemaField("status", "STRING"),
        ],
    },
    "order_items": {
        "table_name": "raw_order_items",
        "schema": [
            bigquery.SchemaField("order_item_id", "INTEGER"),
            bigquery.SchemaField("order_id", "INTEGER"),
            bigquery.SchemaField("product_id", "INTEGER"),
            bigquery.SchemaField("quantity", "INTEGER"),
            bigquery.SchemaField("unit_price", "FLOAT"),
            bigquery.SchemaField("line_total", "FLOAT"),
        ],
    },
    "payments": {
        "table_name": "raw_payments",
        "schema": [
            bigquery.SchemaField("payment_id", "INTEGER"),
            bigquery.SchemaField("order_id", "INTEGER"),
            bigquery.SchemaField("payment_method", "STRING"),
            bigquery.SchemaField("payment_status", "STRING"),
            bigquery.SchemaField("payment_amount", "FLOAT"),
        ],
    },
}


def load_csv_from_gcs_to_bigquery(source_name, config):
    client = bigquery.Client(project=GCP_PROJECT_ID)

    today = datetime.today()
    year = today.strftime("%Y")
    month = today.strftime("%m")
    day = today.strftime("%d")
    date_string = today.strftime("%Y-%m-%d")

    gcs_uri = (
        f"gs://{GCS_BUCKET_NAME}/raw/{source_name}/"
        f"year={year}/month={month}/day={day}/{source_name}_{date_string}.csv"
    )

    table_id = f"{GCP_PROJECT_ID}.{BQ_RAW_DATASET}.{config['table_name']}"

    job_config = bigquery.LoadJobConfig(
        schema=config["schema"],
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )

    load_job = client.load_table_from_uri(
        gcs_uri,
        table_id,
        job_config=job_config,
        location=BQ_LOCATION,
    )

    load_job.result()

    destination_table = client.get_table(table_id)

    print(
        f"Loaded {destination_table.num_rows} rows into {table_id} from {gcs_uri}"
    )


def load_all_tables():
    for source_name, config in TABLE_CONFIGS.items():
        load_csv_from_gcs_to_bigquery(source_name, config)

    print("All raw tables loaded into BigQuery successfully.")


if __name__ == "__main__":
    load_all_tables()