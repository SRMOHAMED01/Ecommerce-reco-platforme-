import pytest
from fastapi.testclient import TestClient

from backend.app.main import app
from data_pipeline.build_warehouse import build_warehouse


@pytest.fixture(scope="session")
def demo_warehouse(tmp_path_factory):
    directory = tmp_path_factory.mktemp("warehouse")
    warehouse = directory / "test.duckdb"
    build_warehouse(warehouse, directory, demo=True)
    return warehouse


@pytest.fixture
def client(monkeypatch, demo_warehouse):
    monkeypatch.setenv("WAREHOUSE_PATH", str(demo_warehouse))
    with TestClient(app) as test_client:
        yield test_client
