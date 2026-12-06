import os
import requests

API_KEY = os.environ["HUMANITIX_API_KEY"]

EVENT_ID = "6b025136f09d24c75532449f"

headers = {
    "x-api-key": API_KEY
}

url = f"https://api.humanitix.com/v1/events/{EVENT_ID}/orders?page=1"

response = requests.get(url, headers=headers)

print("Status:", response.status_code)

if response.ok:
    data = response.json()

    print("Keys:")
    print(data.keys())

    if "data" in data:
        print("Orders returned:", len(data["data"]))
else:
    print(response.text)