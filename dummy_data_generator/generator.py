"""Random dummy data generation for samples and orders."""

import random
from datetime import datetime, timedelta

from dummy_data_generator.db import ORDER_STATUSES

SAMPLE_TYPES = ["Wafer", "Die", "Package", "Substrate", "Module"]
SAMPLE_GRADES = ["A", "B", "C", "Premium", "Standard"]

CUSTOMERS = [
    "SEC Foundry", "SK Hynix", "LG Innotek", "Micron Korea", "TSMC",
    "Amkor Technology", "ASE Group", "DB HiTek", "Hana Micron", "Nepes",
]


def _new_id(prefix, index):
    return f"{prefix}-{index:05d}"


def generate_sample(index):
    sample_type = random.choice(SAMPLE_TYPES)
    grade = random.choice(SAMPLE_GRADES)
    return {
        "id": _new_id("SMP", index),
        "name": f"{sample_type}-{grade}",
        "avg_production_time": random.randint(10, 300),
        "yield_rate": round(random.uniform(0.5, 0.99), 2),
        "stock": random.randint(0, 500),
    }


def generate_order(index, sample_ids):
    created_at = datetime.now() - timedelta(days=random.randint(0, 60))
    return {
        "id": _new_id("ORD", index),
        "customer_name": random.choice(CUSTOMERS),
        "sample_id": random.choice(sample_ids),
        "quantity": random.randint(1, 200),
        "status": random.choice(ORDER_STATUSES),
        "created_at": created_at.isoformat(timespec="seconds"),
    }
