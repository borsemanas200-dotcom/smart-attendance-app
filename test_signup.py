import requests
import json

url = "http://localhost:8000/auth/signup"
payload = {
    "name": "Test User",
    "email": "test@example.com",
    "password": "password123",
    "role": "student",
    "goals": ["Python"]
}
headers = {"Content-Type": "application/json"}

try:
    print(f"Sending request to {url}...")
    response = requests.post(url, json=payload, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
