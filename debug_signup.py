import requests
import time

url = "http://127.0.0.1:8000/auth/signup"
# Unique email each time to avoid "Already registered" false positives
email = f"debug_{int(time.time())}@test.com" 

payload = {
    "name": "Debug User",
    "email": email,
    "password": "password123",
    "role": "student",
    "goals": ["Python"]
}

print(f"Attempting Signup for {email}...")
try:
    r = requests.post(url, json=payload, timeout=5)
    print(f"Status Code: {r.status_code}")
    print(f"Response Text: {r.text}")
    
    if r.status_code == 200:
        print("SUCCESS! Backend is working correctly.")
    else:
        print("FAILURE! Backend returned an error.")
except Exception as e:
    print(f"CONNECTION ERROR: {e}")
