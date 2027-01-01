# Data sources

The local demo generates deterministic Olist-shaped CSVs and labels the result as sample data.

For a build with the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), place these files in `data/raw/`:

- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_products_dataset.csv`
- `olist_customers_dataset.csv`
- `olist_order_reviews_dataset.csv`

The pipeline joins orders using `customer_id` and builds shopper profiles with the stable `customer_unique_id`. Sales and purchase history use delivered orders with parseable purchase dates and positive item prices. Reviews are staged for possible later use. The downloadable dataset is separate from the sample data and generated warehouse.
