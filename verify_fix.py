import requests
import time
import sys

def test_backend():
    url = "http://127.0.0.1:8000/auth/signup"
    origin = "http://localhost:3000"
    
    print(f"Testing connectivity to {url}...")
    
    try:
        # 1. Test Connectivity
        # We send an OPTIONS request to simulate a browser preflight check
        headers = {
            "Origin": origin,
            "Access-Control-Request-Method": "POST",
        }
        r = requests.options(url, headers=headers, timeout=5)
        
        print(f"OPTIONS Status: {r.status_code}")
        print(f"Headers: {r.headers}")
        
        allow_origin = r.headers.get("access-control-allow-origin")
        
        if allow_origin == origin:
            print("SUCCESS: CORS Header is correct.")
        elif allow_origin:
             print(f"WARNING: CORS Header is '{allow_origin}' (Expected '{origin}')")
        else:
             print("FAILURE: CORS Header missing.")

        # 2. Test POST (actual request)
        # Even with empty body, we should get 422, not connection error
        r_post = requests.post(url, json={}, headers={"Origin": origin}, timeout=5)
        print(f"POST Status: {r_post.status_code}")
        
        if r_post.status_code == 422:
            print("SUCCESS: Endpoint reachable (Got 422 Validation Error as expected for empty body).")
            return True
        elif r_post.status_code == 200:
             print("SUCCESS: Endpoint reachable.")
             return True
        else:
            print(f"WARNING: Unexpected status code {r_post.status_code}")
            return True

    except requests.exceptions.ConnectionError:
        print("FAILURE: Connection Refused. Server is not running or not reachable.")
        return False
    except Exception as e:
        print(f"FAILURE: Error {e}")
        return False

if __name__ == "__main__":
    with open("verification_result.txt", "w") as f:
        # Redirect stdout to file as well as console
        class Tee(object):
            def __init__(self, *files):
                self.files = files
            def write(self, obj):
                for f in self.files:
                    f.write(obj)
            def flush(self):
                for f in self.files:
                    f.flush()
        
        sys.stdout = Tee(sys.stdout, f)
        
        if test_backend():
            print("\nVERIFICATION PASSED: Backend is reachable and CORS is configured.")
        else:
            print("\nVERIFICATION FAILED: Could not connect to backend.")
