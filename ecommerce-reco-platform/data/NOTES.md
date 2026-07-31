# Notes sur le dataset Olist

BUT DE CE FICHIER
------------------
Documenter les anomalies trouvees en inspectant le dataset avant de
coder quoi que ce soit -- a remplir toi-meme.

CE QUE TU DOIS Y METTRE
--------------------------
- Telecharge : https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- Fichiers a placer dans data/raw/ :
  olist_orders_dataset.csv, olist_order_items_dataset.csv,
  olist_products_dataset.csv, olist_customers_dataset.csv,
  olist_order_reviews_dataset.csv

- [ ] Valeurs distinctes de order_status (identifie lesquelles exclure :
      "canceled", "unavailable" ?)
- [ ] Proportion de product_category_name manquants
- [ ] Format exact de order_purchase_timestamp
- [ ] RAPPEL IMPORTANT : Olist a customer_id (par commande) ET
      customer_unique_id (stable par client) -- toujours utiliser le
      second comme identifiant utilisateur, voir stg_ecommerce_customers.sql
