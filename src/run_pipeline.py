from src.generate_data import save_dataframes
from src.upload_to_gcs import upload_local_data
from src.load_to_bigquery import load_all_tables


def main():
    print("Starting RetailPulse pipeline...")

    save_dataframes()
    upload_local_data()
    load_all_tables()

    print("RetailPulse pipeline completed successfully.")


if __name__ == "__main__":
    main()