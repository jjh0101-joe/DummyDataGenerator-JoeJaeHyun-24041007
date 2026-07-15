"""SQLite persistence layer for the dummy data generator.

Schema mirrors the domain model described in project.md:
- samples: 시료 마스터 (평균 생산시간, 수율, 현재 재고)
- orders: 주문 (고객명, 시료, 수량, 상태 라이프사이클)
"""

import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "dummy_data.db"

ORDER_STATUSES = ("RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE")

SCHEMA = """
CREATE TABLE IF NOT EXISTS samples (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    avg_production_time INTEGER NOT NULL,
    yield_rate REAL NOT NULL,
    stock INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
    id TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    sample_id TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (sample_id) REFERENCES samples(id)
);
"""


def connect(db_path=DEFAULT_DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


def insert_sample(conn, sample):
    conn.execute(
        "INSERT INTO samples (id, name, avg_production_time, yield_rate, stock) "
        "VALUES (:id, :name, :avg_production_time, :yield_rate, :stock)",
        sample,
    )
    conn.commit()


def insert_order(conn, order):
    conn.execute(
        "INSERT INTO orders (id, customer_name, sample_id, quantity, status, created_at) "
        "VALUES (:id, :customer_name, :sample_id, :quantity, :status, :created_at)",
        order,
    )
    conn.commit()


def fetch_sample_ids(conn):
    rows = conn.execute("SELECT id FROM samples").fetchall()
    return [row[0] for row in rows]
