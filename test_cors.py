import requests

print("Testing Backend Connectivity and CORS...")
url = "http://127.0.0.1:8000/"
try:
    print(f"GET {url}")
    r = requests.get(url, timeout=2)
    print(f"Status: {r.status_code}")
    print(f"Headers: {r.headers}")
    if "access-control-allow-origin" in r.headers:
        print(f"CORS Origin: {r.headers['access-control-allow-origin']}")
    else:
        print("CORS Header missing!")
except Exception as e:
    print(f"Failed to connect: {e}")

print("\nTesting Signup Endpoint Reachability...")
url = "http://127.0.0.1:8000/auth/signup"
try:
    r = requests.post(url, json={}, timeout=2) # Sending empty json just to check connectivity
    print(f"Status: {r.status_code}") # Should be 422 Unprocessable Entity if connected
except Exception as e:
    print(f"Failed: {e}")
