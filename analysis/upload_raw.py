from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_PATH = PROJECT_ROOT / "data" / "raw"

tables = {
    "customers": pd.read_csv(
        RAW_PATH / "olist_customers_dataset.csv"
    ),
    "geolocation": pd.read_csv(
        RAW_PATH / "olist_geolocation_dataset.csv"
    ),
    "orders": pd.read_csv(
        RAW_PATH / "olist_orders_dataset.csv"
    ),
    "order_items": pd.read_csv(
        RAW_PATH / "olist_order_items_dataset.csv"
    ),
    "payments": pd.read_csv(
        RAW_PATH / "olist_order_payments_dataset.csv"
    ),
    "reviews": pd.read_csv(
        RAW_PATH / "olist_order_reviews_dataset.csv"
    ),
    "products": pd.read_csv(
        RAW_PATH / "olist_products_dataset.csv"
    ),
    "sellers": pd.read_csv(
        RAW_PATH / "olist_sellers_dataset.csv"
    ),
    "category_translation": pd.read_csv(
        RAW_PATH / "product_category_name_translation.csv"
    ),
}