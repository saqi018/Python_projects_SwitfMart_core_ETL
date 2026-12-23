import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

output_path = Path("data/raw/raw_orders.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

customers = ["  ali khan ", "SANA AHMED", "Bilal Tariq", "  usman ", "", "Ayesha Noor", "zainab_r"]
hubs = ["Hub-1", "hub-2", " HUB-3 ", "Hub-1", ""]
statuses = ["Delivered", "delivered", "DELIVERED ", "Pending", "Cancelled", "unknown"]
date_formats = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"]

rows = []
base_date = datetime(2026, 12, 1)

for i in range(1, 101):
    # Har 12th order ko jaan bujh kar duplicate ID dena
    order_id = f"ORD-{1000 + (i - 1 if i % 12 == 0 else i)}"
    customer = random.choice(customers)
    hub = random.choice(hubs)
    status = random.choice(statuses)

    # Kuch amounts kharab/negative/empty rakhna
    bad_amount_roll = random.random()
    if bad_amount_roll < 0.08:
        amount = ""
    elif bad_amount_roll < 0.14:
        amount = str(-random.randint(100, 900))
    elif bad_amount_roll < 0.19:
        amount = "N/A"
    else:
        amount = str(round(random.uniform(500, 8500), 2))

    # Alag-alag date formats mix karna
    dt = base_date + timedelta(days=random.randint(0, 20))
    order_date = dt.strftime(random.choice(date_formats)) if random.random() > 0.05 else "invalid-date"

    rows.append([order_id, customer, hub, amount, status, order_date])

with open(output_path, mode="w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id", "customer_name", "hub_id", "order_amount", "status", "order_date"])
    writer.writerows(rows)

print(f"Done! {len(rows)} messy rows saved to {output_path}")
