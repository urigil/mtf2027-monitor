import os
import requests
import json

API_KEY = os.environ["HUMANITIX_API_KEY"]

headers = {
    "x-api-key": API_KEY
}

url = "https://api.humanitix.com/v1/events/6b025136f09d24c75532449f/orders?page=1"

response = requests.get(url, headers=headers)

print("Status:", response.status_code)
print()
print(json.dumps(response.json(), indent=2)[:5000])