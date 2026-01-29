import requests
import json

# Test the /auth/register endpoint
def test_register():
    url = "http://localhost:8000/api/v1/auth/register"

    # Sample user data for registration
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "TestPass123!"
    }

    headers = {
        "Content-Type": "application/json"
    }

    try:
        print("Testing /auth/register endpoint...")
        response = requests.post(url, headers=headers, data=json.dumps(user_data))

        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")

        if response.status_code == 200:
            print("✅ Register endpoint working correctly!")
            return True
        else:
            print("❌ Register endpoint failed!")
            return False

    except Exception as e:
        print(f"❌ Error testing register endpoint: {e}")
        return False

if __name__ == "__main__":
    test_register()