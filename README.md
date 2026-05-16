# RetailPulse: Cloud E-Commerce Data Engineering Pipeline

RetailPulse is an end-to-end cloud data engineering project that simulates an e-commerce data platform. The pipeline generates synthetic customer, product, order, order item, and payment data using Python, uploads raw CSV files to Google Cloud Storage, and loads them into BigQuery raw tables for downstream analytics.

## Tech Stack

- Python
- Google Cloud Storage
- BigQuery
- Pandas
- Faker
- Google Cloud Python SDK

## Current Pipeline

1. Generate synthetic e-commerce data using Python.
2. Save source files as CSV.
3. Upload raw files to Google Cloud Storage.
4. Load raw files into BigQuery bronze tables.

## Current Architecture

Python Data Generator
→ Local CSV Files
→ Google Cloud Storage Raw Zone
→ BigQuery Bronze Dataset