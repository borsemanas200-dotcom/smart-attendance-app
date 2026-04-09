import requests
import json
import time

url = "http://127.0.0.1:8000/auth/signup"

payload = {
    "name": "Teacher Debug",
    "email": "teacher_debug@test.com",
    "password": "password123",
    "role": "teacher",
    "goals": []
}

try:
    print("Sending Signup Request...")
    start = time.time()
    response = requests.post(url, json=payload, timeout=10)
    end = time.time()
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    print(f"Time Taken: {end - start:.2f}s")
    
except Exception as e:
    with open("signup_test.log", "w") as f:
        f.write(f"Error: {e}")

# write success too
if 'response' in locals():
    with open("signup_test.log", "w") as f:
        f.write(f"Status: {response.status_code}\nBody: {response.text}")
