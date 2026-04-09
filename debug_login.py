import requests
import sys

url = "http://127.0.0.1:8000/auth/login"
# Change these credentials to what you just signed up with, or I can try to create a temp user first if needed.
# For now, I'll try to signup a fresh user to ensure it exists, then login.

signup_url = "http://127.0.0.1:8000/auth/signup"
email = "login_test@example.com"
password = "password123"

def test_login_flow():
    # 1. Signup (to ensure user exists)
    try:
        print(f"1. Signing up {email}...")
        r = requests.post(signup_url, json={
            "name": "Login Tester",
            "email": email,
            "password": password,
            "role": "student",
            "goals": ["Test"]
        }, timeout=5)
        print(f"   Signup Status: {r.status_code}")
        if r.status_code not in [200, 400]: # 400 is ok if already exists
            print(f"   Signup Failed: {r.text}")
            return
    except Exception as e:
        print(f"   Signup Connection Error: {e}")
        return

    # 2. Login
    try:
        print(f"\n2. Logging in {email}...")
        r = requests.post(url, json={
            "email": email,
            "password": password
        }, timeout=5)
        
        print(f"   Login Status: {r.status_code}")
        print(f"   Login Response: {r.text}")
        
        if r.status_code == 200:
            print("SUCCESS: Login endpoint is working!")
        else:
            print("FAILURE: Login endpoint returned error.")

    except Exception as e:
        print(f"   Login Connection Error: {e}")

if __name__ == "__main__":
    test_login_flow()
