import os
import requests

API_KEY = os.environ["HUMANITIX_API_KEY"]
EVENT_ID = "6b025136f09d24c75532449f"

headers = {
    "x-api-key": API_KEY
}

page = 1
total_orders = 0

while True:

    url = (
        f"https://api.humanitix.com/v1/events/"
        f"{EVENT_ID}/orders?page={page}"
    )

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    data = response.json()

    orders = data.get("data", [])

    if not orders:
        break

    total_orders += len(orders)

    print(f"Page {page}: {len(orders)} orders")

    page += 1

print()
print(f"Total orders: {total_orders}")