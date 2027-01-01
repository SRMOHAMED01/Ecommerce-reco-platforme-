"""Generate deterministic Olist-shaped sample data without an external download."""
import csv
from datetime import date, timedelta
from pathlib import Path

from data_pipeline.ingestion.load_ecommerce_raw import FILES

PRODUCTS = (
    ("field-notebook", "Field Notebook", "Stationery", 14),
    ("desk-planner", "Desk Planner", "Stationery", 22),
    ("pencil-set", "Graphite Pencil Set", "Stationery", 12),
    ("utility-tote", "Utility Tote", "Everyday Carry", 34),
    ("canvas-pouch", "Canvas Pouch", "Everyday Carry", 18),
    ("insulated-bottle", "Insulated Bottle", "Everyday Carry", 29),
    ("linen-napkins", "Linen Napkins", "Home Goods", 26),
    ("ceramic-mug", "Ceramic Mug", "Home Goods", 24),
    ("glass-carafe", "Glass Carafe", "Home Goods", 38),
)


def write_demo(raw_dir: Path) -> None:
    customers, orders, items, reviews = [], [], [], []
    start = date(2026, 1, 1)
    for day in range(84):
        purchased_at = start + timedelta(days=day)
        for index, (product_id, _, _, price) in enumerate(PRODUCTS):
            units = (day + index * 3) % (index % 3 + 3)
            units += int(purchased_at.weekday() < 5 and index % 3 == 0)
            if not units:
                continue
            order_id = f"order-{day}-{index}"
            customer_id = f"customer-{day}-{index}"
            profile = f"demo-{index // 3 + 1}"
            if (day + index) % 5 == 0:
                profile = f"visitor-{day % 4}"
            customers.append((customer_id, profile, "São Paulo", "SP"))
            orders.append((order_id, customer_id, "delivered", str(purchased_at)))
            reviews.append((order_id, 4 + day % 2))
            for item in range(1, units + 1):
                items.append((order_id, item, product_id, price, 5))

    tables = {
        "customers": (("customer_id", "customer_unique_id", "customer_city", "customer_state"), customers),
        "orders": (("order_id", "customer_id", "order_status", "order_purchase_timestamp"), orders),
        "order_items": (("order_id", "order_item_id", "product_id", "price", "freight_value"), items),
        "products": (
            ("product_id", "product_category_name"),
            [(product_id, category) for product_id, _, category, _ in PRODUCTS],
        ),
        "reviews": (("order_id", "review_score"), reviews),
    }
    for table, (header, rows) in tables.items():
        with (raw_dir / FILES[table]).open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(header)
            writer.writerows(rows)
