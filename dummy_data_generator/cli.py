"""CLI for generating dummy data and inserting it directly into the DB."""

import argparse

from dummy_data_generator import db, generator


def run(sample_count, order_count, db_path):
    conn = db.connect(db_path)
    try:
        for i in range(1, sample_count + 1):
            sample = generator.generate_sample(i)
            db.insert_sample(conn, sample)
            print(f"[SAMPLE] inserted {sample['id']} ({sample['name']})")

        sample_ids = db.fetch_sample_ids(conn)
        if not sample_ids:
            print("No samples available; skipping order generation.")
            return

        for i in range(1, order_count + 1):
            order = generator.generate_order(i, sample_ids)
            db.insert_order(conn, order)
            print(f"[ORDER] inserted {order['id']} -> {order['status']}")
    finally:
        conn.close()


def main():
    parser = argparse.ArgumentParser(description="Generate dummy sample/order data.")
    parser.add_argument("--samples", type=int, default=20, help="number of samples to generate")
    parser.add_argument("--orders", type=int, default=100, help="number of orders to generate")
    parser.add_argument("--db", type=str, default=str(db.DEFAULT_DB_PATH), help="sqlite db file path")
    args = parser.parse_args()

    run(args.samples, args.orders, args.db)


if __name__ == "__main__":
    main()
