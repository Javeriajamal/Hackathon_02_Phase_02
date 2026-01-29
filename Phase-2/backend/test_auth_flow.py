"""
Basic test script to verify the authentication and task management flow.
This script tests the main functionality without requiring a running server.
"""
import asyncio
from sqlmodel import SQLModel, create_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from database import test_db_connection, async_engine
from models.user import User, UserCreate
from models.task import Task, TaskCreate
from services.auth_service import register_user, login_user
from services.task_service import create_task_for_user, get_tasks_for_user
from utils.security import get_password_hash
from datetime import datetime
import uuid


async def test_database_connection():
    """Test database connectivity."""
    print("Testing database connection...")
    success = await test_db_connection()
    if success:
        print("✓ Database connection successful")
    else:
        print("✗ Database connection failed")
    return success


async def test_auth_flow():
    """Test the complete authentication flow."""
    print("\nTesting authentication flow...")

    # Create a test session
    async with AsyncSession(async_engine) as session:
        # Test user data
        test_user_data = UserCreate(
            email="test@example.com",
            username="testuser",
            password="SecurePass123!"
        )

        # Test registration
        print("  - Testing user registration...")
        user_public = register_user(session, test_user_data)
        if user_public:
            print(f"  ✓ User registered successfully: {user_public.email}")
            user_id = user_public.id
        else:
            print("  ✗ User registration failed")
            return False

        # Test login
        print("  - Testing user login...")
        login_result = login_user(session, "test@example.com", "SecurePass123!")
        if login_result:
            print(f"  ✓ User logged in successfully: {login_result['user'].email}")
            access_token = login_result['access_token']
        else:
            print("  ✗ User login failed")
            return False

        # Test task creation
        print("  - Testing task creation...")
        task_data = TaskCreate(
            title="Test Task",
            description="This is a test task",
            priority="medium"
        )
        task_public = create_task_for_user(session, task_data, user_id)
        if task_public:
            print(f"  ✓ Task created successfully: {task_public.title}")
            task_id = task_public.id
        else:
            print("  ✗ Task creation failed")
            return False

        # Test task retrieval
        print("  - Testing task retrieval...")
        tasks, total = get_tasks_for_user(session, user_id)
        if tasks and len(tasks) > 0:
            print(f"  ✓ Retrieved {len(tasks)} tasks for user")
        else:
            print("  ✗ Task retrieval failed")
            return False

    print("✓ Authentication flow test completed successfully")
    return True


async def main():
    """Main test function."""
    print("Starting authentication and task management system tests...\n")

    # Test database connection
    db_success = await test_database_connection()
    if not db_success:
        print("Cannot proceed without database connection.")
        return False

    # Test auth flow
    auth_success = await test_auth_flow()

    if auth_success:
        print("\n🎉 All tests passed! The authentication and task management system is working correctly.")
        return True
    else:
        print("\n❌ Some tests failed. Please check the implementation.")
        return False


if __name__ == "__main__":
    asyncio.run(main())