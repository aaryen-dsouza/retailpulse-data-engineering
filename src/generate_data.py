import os
import random
from datetime import datetime, timedelta

import pandas as pd
from faker import Faker

from src.config import LOCAL_DATA_PATH

fake = Faker()


def create_output_folder():
    os.makedirs(LOCAL_DATA_PATH, exist_ok=True)


def generate_customers(num_customers=100):
    customers = []

    for customer_id in range(1, num_customers + 1):
        customers.append({
            "customer_id": customer_id,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.email(),
            "city": fake.city(),
            "province": fake.state(),
            "signup_date": fake.date_between(start_date="-2y", end_date="today")
        })

    return pd.DataFrame(customers)


def generate_products():
    categories = ["Electronics", "Fashion", "Home", "Beauty", "Sports", "Books"]
    products = []

    for product_id in range(1, 51):
        category = random.choice(categories)
        products.append({
            "product_id": product_id,
            "product_name": f"{category} Product {product_id}",
            "category": category,
            "price": round(random.uniform(10, 500), 2)
        })

    return pd.DataFrame(products)


def generate_orders(customers_df, num_orders=300):
    orders = []
    statuses = ["completed", "cancelled", "returned"]

    for order_id in range(1, num_orders + 1):
        customer_id = random.choice(customers_df["customer_id"].tolist())
        order_date = fake.date_between(start_date="-180d", end_date="today")

        orders.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "order_date": order_date,
            "status": random.choices(statuses, weights=[0.82, 0.10, 0.08])[0]
        })

    return pd.DataFrame(orders)


def generate_order_items(orders_df, products_df):
    order_items = []
    order_item_id = 1

    for _, order in orders_df.iterrows():
        number_of_items = random.randint(1, 4)

        for _ in range(number_of_items):
            product = products_df.sample(1).iloc[0]
            quantity = random.randint(1, 3)

            order_items.append({
                "order_item_id": order_item_id,
                "order_id": order["order_id"],
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": product["price"],
                "line_total": round(quantity * product["price"], 2)
            })

            order_item_id += 1

    return pd.DataFrame(order_items)


def generate_payments(orders_df, order_items_df):
    payments = []
    payment_methods = ["credit_card", "debit_card", "paypal", "gift_card"]

    order_totals = (
        order_items_df
        .groupby("order_id", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "payment_amount"})
    )

    orders_with_totals = orders_df.merge(order_totals, on="order_id", how="left")

    for payment_id, row in enumerate(orders_with_totals.itertuples(), start=1):
        if row.status == "completed":
            payment_status = "paid"
        elif row.status == "cancelled":
            payment_status = "failed"
        else:
            payment_status = "refunded"

        payments.append({
            "payment_id": payment_id,
            "order_id": row.order_id,
            "payment_method": random.choice(payment_methods),
            "payment_status": payment_status,
            "payment_amount": round(row.payment_amount, 2)
        })

    return pd.DataFrame(payments)


def save_dataframes():
    create_output_folder()

    customers_df = generate_customers()
    products_df = generate_products()
    orders_df = generate_orders(customers_df)
    order_items_df = generate_order_items(orders_df, products_df)
    payments_df = generate_payments(orders_df, order_items_df)

    datasets = {
        "customers": customers_df,
        "products": products_df,
        "orders": orders_df,
        "order_items": order_items_df,
        "payments": payments_df
    }

    today = datetime.today().strftime("%Y-%m-%d")

    for name, df in datasets.items():
        file_path = f"{LOCAL_DATA_PATH}/{name}_{today}.csv"
        df.to_csv(file_path, index=False)
        print(f"Generated {file_path}")

    print("Data generation completed successfully.")


if __name__ == "__main__":
    save_dataframes()