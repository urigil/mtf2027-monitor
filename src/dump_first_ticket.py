import os
import json
import requests

API_KEY = os.environ["HUMANITIX_API_KEY"]

EVENT_ID = "6b025136f09d24c75532449f"

headers = {
    "x-api-key": API_KEY
}

url = f"https://api.humanitix.com/v1/events/{EVENT_ID}/tickets?page=1"

response = requests.get(url, headers=headers)
response.raise_for_status()

data = response.json()

print("Top level keys:")
print(list(data.keys()))
print()

tickets = data.get("tickets", [])

print(f"Tickets found: {len(tickets)}")
print()

if tickets:
    print(json.dumps(tickets[0], indent=2))