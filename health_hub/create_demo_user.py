"""
Create a demo user for testing the authentication system
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'health_hub.settings')
django.setup()

from django.contrib.auth.models import User

def create_demo_user():
    """Create a demo user if it doesn't exist"""
    username = 'demo'
    password = 'demo1234'
    email = 'demo@healthhub.com'
    
    if User.objects.filter(username=username).exists():
        print(f"✅ Demo user '{username}' already exists!")
        user = User.objects.get(username=username)
        # Update password in case it changed
        user.set_password(password)
        user.save()
        print(f"   Password updated to: {password}")
    else:
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name='Demo',
            last_name='User'
        )
        print(f"✅ Demo user created successfully!")
    
    print(f"\n📋 Demo Account Credentials:")
    print(f"   Username: {username}")
    print(f"   Password: {password}")
    print(f"   Email: {email}")
    print(f"\n🌐 Login at: http://127.0.0.1:8000/auth/login/")

if __name__ == '__main__':
    create_demo_user()
