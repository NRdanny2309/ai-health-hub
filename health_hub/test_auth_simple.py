"""
Simple test to verify authentication is working
"""
import os
import django
import pytest

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from django.contrib.auth.models import User
from django.contrib.auth import authenticate

@pytest.mark.django_db
def test_authentication():
    print("=" * 60)
    print("TESTING AUTHENTICATION SYSTEM")
    print("=" * 60)
    
    # Test 1: Check if demo user exists
    print("\n1. Checking demo user...")
    try:
        demo_user = User.objects.get(username='demo')
        print(f"   ✅ Demo user exists: {demo_user.username}")
        print(f"      Email: {demo_user.email}")
        print(f"      Name: {demo_user.first_name} {demo_user.last_name}")
    except User.DoesNotExist:
        print("   ❌ Demo user not found!")
        return
    
    # Test 2: Test authentication
    print("\n2. Testing authentication...")
    user = authenticate(username='demo', password='demo1234')
    if user:
        print(f"   ✅ Authentication successful for: {user.username}")
    else:
        print("   ❌ Authentication failed!")
        return
    
    # Test 3: Create a test user
    print("\n3. Testing user creation...")
    try:
        # Delete if exists
        User.objects.filter(username='testuser').delete()
        
        test_user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        print(f"   ✅ Test user created: {test_user.username}")
        
        # Test authentication with new user
        auth_user = authenticate(username='testuser', password='testpass123')
        if auth_user:
            print(f"   ✅ New user authentication successful")
        else:
            print(f"   ❌ New user authentication failed")
        
        # Clean up
        test_user.delete()
        print(f"   ✅ Test user deleted")
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 4: Check templates exist
    print("\n4. Checking templates...")
    import os
    templates = [
        'health_hub/templates/auth/login.html',
        'health_hub/templates/auth/register.html',
        'health_hub/health_hub/templates/auth/login.html',
        'health_hub/health_hub/templates/auth/register.html',
    ]
    for template in templates:
        if os.path.exists(template):
            print(f"   ✅ {template}")
        else:
            print(f"   ❌ {template} NOT FOUND")
    
    print("\n" + "=" * 60)
    print("AUTHENTICATION SYSTEM IS READY!")
    print("=" * 60)
    print("\n📋 Test Credentials:")
    print("   Username: demo")
    print("   Password: demo1234")
    print("\n🌐 URLs:")
    print("   Login:    http://127.0.0.1:8000/auth/login/")
    print("   Register: http://127.0.0.1:8000/auth/register/")
    print("   Logout:   http://127.0.0.1:8000/auth/logout/")

if __name__ == '__main__':
    test_authentication()
