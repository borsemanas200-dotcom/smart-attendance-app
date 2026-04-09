import requests
import json
from datetime import datetime

try:
    print(f"Checking API at {datetime.now()}...")
    response = requests.get("http://127.0.0.1:8000/schedule/today", timeout=5)
    print(f"Status Code: {response.status_code}")
    print("Response Body:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")
