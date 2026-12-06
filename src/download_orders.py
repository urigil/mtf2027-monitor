import json
import os
from pathlib import Path

import requests

API_KEY = os.environ["HUMANITIX_API_KEY"]
EVENT_ID = "6b025136f09d24c75532449f"

headers = {
    "x-api-key": API_KEY
}

all_orders = []
page = 1

while True:
    url = f"https://api.humanitix.com/v1/events/{EVENT_ID}/orders?page={page}"

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    payload = response.json()
    orders = payload.get("orders", [])

    if not orders:
        break

    all_orders.extend(orders)
    page += 1

Path("output").mkdir(exist_ok=True)

with open("output/orders.json", "w", encoding="utf-8") as f:
    json.dump(all_orders, f, indent=2)

print(f"Downloaded {len(all_orders)} orders")