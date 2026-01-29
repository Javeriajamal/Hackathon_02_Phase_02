import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from unittest.mock import MagicMock, patch
from fastapi.testclient import TestClient
from main import app

def test_register_endpoint_functionality():
    """Test the register endpoint functionality using TestClient"""
    client = TestClient(app)

    # Test data for registration
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "TestPass123!"
    }

    print("Testing /auth/register endpoint functionality...")

    try:
        # Make a POST request to the register endpoint
        response = client.post("/api/v1/auth/register", json=user_data)

        print(f"Response status code: {response.status_code}")
        print(f"Response content: {response.json()}")

        # Check if the response is as expected
        if response.status_code == 200:
            response_data = response.json()

            # Check if required fields are present in the response
            required_fields = ["id", "email", "username", "is_active", "created_at", "uuid", "access_token", "token_type", "expires_in"]
            missing_fields = [field for field in required_fields if field not in response_data]

            if not missing_fields:
                print("[OK] Register endpoint responded with all required fields")
                print(f"[OK] User created with ID: {response_data['id']}")
                print(f"[OK] Access token generated: {'Yes' if 'access_token' in response_data else 'No'}")
                return True
            else:
                print(f"[WARNING] Missing fields in response: {missing_fields}")
                # This might be expected if the user already exists
                if "detail" in response_data and "already registered" in response_data.get("detail", ""):
                    print("[OK] User already exists (expected for repeated test)")
                    return True
                return False
        elif response.status_code == 400:
            response_data = response.json()
            if "already registered" in response_data.get("detail", ""):
                print("[OK] User already exists (expected for repeated test)")
                return True
            else:
                print(f"[ERROR] Registration failed with error: {response_data}")
                return False
        else:
            print(f"[ERROR] Unexpected status code: {response.status_code}")
            return False

    except Exception as e:
        print(f"[ERROR] Exception during register test: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_health_endpoint():
    """Test the health endpoint"""
    client = TestClient(app)

    print("\nTesting /health endpoint...")

    try:
        response = client.get("/health")
        if response.status_code == 200:
            print("[OK] Health endpoint working correctly")
            return True
        else:
            print(f"[ERROR] Health endpoint returned status: {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Exception during health test: {e}")
        return False

if __name__ == "__main__":
    print("Running functional tests for backend endpoints...\n")

    # Test the health endpoint first
    health_ok = test_health_endpoint()

    # Test the register endpoint
    register_ok = test_register_endpoint_functionality()

    print(f"\nSummary:")
    print(f"- Health endpoint: {'[OK]' if health_ok else '[FAILED]'}")
    print(f"- Register endpoint: {'[OK]' if register_ok else '[FAILED]'}")

    if health_ok and register_ok:
        print("\n[SUCCESS] All functional tests passed!")
        print("The backend is running successfully and the /auth/register endpoint works as expected.")
    else:
        print("\n[ERROR] Some functional tests failed.")