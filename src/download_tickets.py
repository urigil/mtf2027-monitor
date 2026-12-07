import os
import json
from pathlib import Path
import requests

API_KEY = os.environ["HUMANITIX_API_KEY"]

EVENT_ID = "6b025136f09d24c75532449f"

headers = {
    "x-api-key": API_KEY
}

all_tickets = []
page = 1

while True:
    url = f"https://api.humanitix.com/v1/events/{EVENT_ID}/tickets?page={page}"

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    payload = response.json()

    tickets = payload.get("tickets", [])

    if not tickets:
        break

    print(f"Page {page}: {len(tickets)} tickets")

    all_tickets.extend(tickets)
    page += 1

Path("output").mkdir(exist_ok=True)

with open("output/tickets.json", "w", encoding="utf-8") as f:
    json.dump(all_tickets, f, indent=2)

print()
print(f"Saved {len(all_tickets)} tickets to output/tickets.json")