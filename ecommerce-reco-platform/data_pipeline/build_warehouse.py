"""Build and validate a new warehouse before publishing it to the API."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import duckdb

from data_pipeline.demo_data import write_demo
from data_pipeline.ingestion.load_ecommerce_raw import load_raw

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "data_pipeline" / "dbt_project"
DEFAULT_WAREHOUSE = ROOT / "warehouse" / "ecommerce.duckdb"


def build_warehouse(warehouse: Path, raw_dir: Path, *, demo: bool = False) -> None:
    warehouse = warehouse.resolve()
    warehouse.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="ecommerce-", dir=warehouse.parent) as work:
        workspace = Path(work)
        if demo:
            raw_dir = workspace / "raw"
            raw_dir.mkdir()
            write_demo(raw_dir)

        staged = workspace / warehouse.name
        load_raw(raw_dir, staged)
        with duckdb.connect(str(staged)) as connection:
            connection.execute("CREATE TABLE raw.build_metadata AS SELECT ? AS dataset", ["demo" if demo else "olist"])
        env = {**os.environ, "WAREHOUSE_PATH": str(staged)}
        subprocess.run(
            [
                sys.executable, "-m", "dbt.cli.main", "build",
                "--project-dir", str(PROJECT), "--profiles-dir", str(PROJECT),
                "--target-path", str(workspace / "target"), "--log-path", str(workspace / "logs"),
            ],
            env=env,
            check=True,
        )
        os.replace(staged, warehouse)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Use built-in synthetic Olist-shaped data.")
    parser.add_argument("--raw-dir", type=Path, default=ROOT / "data" / "raw")
    parser.add_argument("--warehouse", type=Path, default=Path(os.getenv("WAREHOUSE_PATH", str(DEFAULT_WAREHOUSE))))
    args = parser.parse_args()
    build_warehouse(args.warehouse, args.raw_dir, demo=args.demo)


if __name__ == "__main__":
    main()
