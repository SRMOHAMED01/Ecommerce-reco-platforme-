from datetime import date, timedelta

from fastapi.testclient import TestClient

from backend.app.main import app


def test_catalog_and_detail(client):
    assert client.get("/health").json() == {"status": "ok"}
    products = client.get("/api/products?limit=2").json()
    next_products = client.get("/api/products?limit=2&offset=2").json()
    assert len(products) == 2
    assert products[0]["units_sold"] >= products[1]["units_sold"]
    assert {row["product_id"] for row in products}.isdisjoint(row["product_id"] for row in next_products)
    product = products[0]
    assert client.get("/api/products/" + product["product_id"]).json() == product
    assert client.get("/api/products/missing").status_code == 404


def test_forecast_anchors_to_the_warehouse_calendar(client):
    response = client.get("/api/forecast/field-notebook?horizon_days=7")
    assert response.status_code == 200
    forecast = response.json()
    assert forecast["as_of"] == client.get("/api/admin/summary").json()["data_through"]
    assert len(forecast["points"]) == 7
    assert date.fromisoformat(forecast["points"][0]["date"]) == date.fromisoformat(forecast["as_of"]) + timedelta(days=1)
    assert forecast["holdout_days"] == 14
    assert forecast["projected_units"] == round(sum(point["predicted_units"] for point in forecast["points"]), 2)
    assert client.get("/api/forecast/field-notebook?horizon_days=0").status_code == 422


def test_missing_warehouse_returns_actionable_error(monkeypatch, tmp_path):
    monkeypatch.setenv("WAREHOUSE_PATH", str(tmp_path / "missing.duckdb"))
    response = TestClient(app).get("/api/products")
    assert response.status_code == 503
    assert "Build it" in response.json()["detail"]
