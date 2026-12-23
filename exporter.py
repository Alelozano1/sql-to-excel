"""Core logic: run a parameterised query for a list of IDs and save the result to Excel."""

from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import bindparam, create_engine, text

load_dotenv()

# Connection string comes from the environment, never from the code.
# Example (MySQL): mysql+pymysql://user:password@host:3306/database
# Default: the local demo database created by create_demo_db.py
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///demo.db")

# Lookup modes the user can pick in the app. Each one filters by a different column.
QUERIES = {
    "Order ID": "o.order_id IN :ids",
    "Coupon code": "c.code IN :ids",
}

BASE_QUERY = """
SELECT
    o.order_id      AS "Order ID",
    e.name          AS "Event",
    cu.full_name    AS "Customer",
    cu.email        AS "Email",
    o.category      AS "Category",
    o.shirt_size    AS "Shirt size",
    c.code          AS "Coupon"
FROM orders AS o
JOIN events    AS e  ON o.event_id = e.event_id
JOIN customers AS cu ON o.customer_id = cu.customer_id
LEFT JOIN coupons AS c ON o.coupon_id = c.coupon_id
WHERE o.status = 'paid'
  AND {filter}
ORDER BY o.order_id
"""


def parse_ids(raw: str) -> list[str]:
    """Accept IDs separated by new lines, commas or spaces, and drop duplicates."""
    parts = raw.replace(",", "\n").split()
    return list(dict.fromkeys(p.strip() for p in parts if p.strip()))


def fetch(ids: list[str], mode: str) -> pd.DataFrame:
    if not ids:
        raise ValueError("Paste at least one ID.")
    if mode not in QUERIES:
        raise ValueError(f"Unknown mode: {mode}")

    # Values are bound as parameters, never formatted into the SQL string.
    sql = text(BASE_QUERY.format(filter=QUERIES[mode])).bindparams(
        bindparam("ids", expanding=True)
    )
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        return pd.read_sql(sql, conn, params={"ids": ids})


def export(ids: list[str], mode: str, folder: Path | None = None) -> Path:
    """Run the query and write an .xlsx to the user's Desktop (or the given folder)."""
    df = fetch(ids, mode)
    folder = folder or Path.home() / "Desktop"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"export_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    df.to_excel(path, index=False)
    return path
