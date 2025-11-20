"""
Test authentication pages to identify issues
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User

def test_auth_pages():
    client = Client()
    
    print("=" * 60)
    print("TESTING AUTHENTICATION PAGES")
    print("=" * 60)
    
    # Test login page GET
    print("\n1. Testing Login Page (GET)...")
    try:
        response = client.get('/auth/login/')
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Login page loads successfully")
        else:
            print(f"   ❌ Login page failed: {response.status_code}")
            print(f"   Content: {response.content[:500]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test register page GET
    print("\n2. Testing Register Page (GET)...")
    try:
        response = client.get('/auth/register/')
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print("   ✅ Register page loads successfully")
        else:
            print(f"   ❌ Register page failed: {response.status_code}")
            print(f"   Content: {response.content[:500]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test login POST with demo user
    print("\n3. Testing Login (POST) with demo user...")
    try:
        response = client.post('/auth/login/', {
            'username': 'demo',
            'password': 'demo1234'
        })
        print(f"   Status: {response.status_code}")
        if response.status_code == 302:  # Redirect on success
            print(f"   ✅ Login successful! Redirects to: {response.url}")
        else:
            print(f"   ❌ Login failed: {response.status_code}")
            if hasattr(response, 'context') and response.context:
                form = response.context.get('form')
                if form and form.errors:
                    print(f"   Form errors: {form.errors}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    # Test register POST
    print("\n4. Testing Register (POST)...")
    try:
        # Delete test user if exists
        User.objects.filter(username='testuser123').delete()
        
        response = client.post('/auth/register/', {
            'username': 'testuser123',
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com',
            'password1': 'testpass123!',
            'password2': 'testpass123!'
        })
        print(f"   Status: {response.status_code}")
        if response.status_code == 302:  # Redirect on success
            print(f"   ✅ Registration successful! Redirects to: {response.url}")
            # Clean up
            User.objects.filter(username='testuser123').delete()
        else:
            print(f"   ❌ Registration failed: {response.status_code}")
            if hasattr(response, 'context') and response.context:
                form = response.context.get('form')
                if form and form.errors:
                    print(f"   Form errors: {form.errors}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("TEST COMPLETE")
    print("=" * 60)

if __name__ == '__main__':
    test_auth_pages()
