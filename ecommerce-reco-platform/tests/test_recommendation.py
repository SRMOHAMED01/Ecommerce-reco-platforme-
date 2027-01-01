def test_profile_changes_ranking_and_explains_reason(client):
    stationery = client.get("/api/recommendations?user_id=demo-1&n=3").json()
    carry = client.get("/api/recommendations?user_id=demo-2&n=3").json()
    assert stationery["method"] == carry["method"] == "category_affinity"
    assert {product["category_name"] for product in stationery["products"]} == {"Stationery"}
    assert {product["category_name"] for product in carry["products"]} == {"Everyday Carry"}
    assert all(product["reason"] == "From a category you buy" for product in carry["products"])


def test_unknown_profile_matches_catalog_popularity(client):
    recommendations = client.get("/api/recommendations?user_id=unknown&n=3").json()
    catalog = client.get("/api/products?limit=3").json()
    assert recommendations["is_cold_start"]
    assert [product["product_id"] for product in recommendations["products"]] == [
        product["product_id"] for product in catalog
    ]
