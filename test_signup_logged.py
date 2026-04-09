import requests
import json
import time

url = "http://localhost:8000/auth/signup"
payload = {
    "name": "Test User",
    "email": f"test_{int(time.time())}@example.com",
    "password": "password123",
    "role": "student",
    "goals": ["Python"]
}
headers = {"Content-Type": "application/json"}

output = []
try:
    output.append(f"Sending request to {url}...")
    response = requests.post(url, json=payload, headers=headers, timeout=10)
    output.append(f"Status Code: {response.status_code}")
    output.append(f"Response: {response.text}")
except Exception as e:
    output.append(f"Error: {e}")

with open("test_outcome.txt", "w") as f:
    f.write("\n".join(output))
