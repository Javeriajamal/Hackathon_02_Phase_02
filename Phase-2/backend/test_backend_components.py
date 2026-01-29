import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

# Test the register functionality by importing and checking the function
def test_register_function_exists():
    try:
        # Import the router to verify the endpoint exists
        from routers.auth import router
        print("[OK] Auth router imported successfully")

        # Check if the register endpoint exists in the router
        register_endpoint = None
        for route in router.routes:
            if hasattr(route, 'methods') and 'POST' in route.methods and '/register' in route.path:
                register_endpoint = route
                break

        if register_endpoint:
            print("[OK] /auth/register endpoint found in router")
            print(f"   Path: {register_endpoint.path}")
            print(f"   Methods: {register_endpoint.methods}")
            print(f"   Name: {register_endpoint.name if hasattr(route, 'name') else 'N/A'}")

            # Import the function to check if it exists
            from routers.auth import register_user
            print("[OK] register_user function found and imported successfully")
            return True
        else:
            print("[ERROR] /auth/register endpoint not found in router")
            return False

    except Exception as e:
        print(f"[ERROR] Error checking register endpoint: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_user_model_and_schemas():
    try:
        # Test if required models and schemas exist
        from models.user import User, UserCreate
        from schemas.user import UserRegistrationResponse
        print("[OK] User models and schemas imported successfully")

        # Test if security utilities exist
        from utils.security import get_password_hash, create_access_token
        print("[OK] Security utilities imported successfully")

        return True
    except Exception as e:
        print(f"[ERROR] Error testing models and utilities: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Testing backend components...")

    print("\n1. Testing register endpoint existence:")
    endpoint_ok = test_register_function_exists()

    print("\n2. Testing required models and utilities:")
    models_ok = test_user_model_and_schemas()

    print(f"\nSummary:")
    print(f"- Register endpoint: {'[OK]' if endpoint_ok else '[FAILED]'}")
    print(f"- Models/utilities: {'[OK]' if models_ok else '[FAILED]'}")

    if endpoint_ok and models_ok:
        print("\n[SUCCESS] All backend components verified successfully!")
        print("The /auth/register endpoint is properly configured.")
    else:
        print("\n[ERROR] Some components failed verification.")