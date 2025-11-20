"""Tests for authentication app."""
import pytest
from django.urls import reverse
from django.contrib.auth.models import User


@pytest.mark.django_db
class TestRegistration:
    """Test user registration."""
    
    def test_register_success(self, client):
        """Test successful user registration."""
        url = reverse('register')
        data = {
            'username': 'newuser',
            'first_name': 'New',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'password1': 'testpass123!',
            'password2': 'testpass123!'
        }
        
        response = client.post(url, data)
        
        # Should redirect after successful registration
        assert response.status_code == 302
        
        # User should be created
        user = User.objects.get(username='newuser')
        assert user.email == 'newuser@example.com'
        assert user.first_name == 'New'
        assert user.last_name == 'User'
        
        # User should be logged in
        assert '_auth_user_id' in client.session
    
    def test_register_password_mismatch(self, client):
        """Test registration with mismatched passwords."""
        url = reverse('register')
        data = {
            'username': 'newuser',
            'first_name': 'New',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'password1': 'testpass123!',
            'password2': 'differentpass123!'
        }
        
        response = client.post(url, data)
        
        # Should not redirect (form has errors)
        assert response.status_code == 200
        
        # User should not be created
        assert not User.objects.filter(username='newuser').exists()
    
    def test_register_duplicate_username(self, client, test_user):
        """Test registration with existing username."""
        url = reverse('register')
        data = {
            'username': test_user.username,
            'first_name': 'New',
            'last_name': 'User',
            'email': 'different@example.com',
            'password1': 'testpass123!',
            'password2': 'testpass123!'
        }
        
        response = client.post(url, data)
        
        # Should not redirect (form has errors)
        assert response.status_code == 200
        
        # Only one user with that username should exist
        assert User.objects.filter(username=test_user.username).count() == 1
    
    def test_register_get_request(self, client):
        """Test GET request to registration page."""
        url = reverse('register')
        response = client.get(url)
        
        assert response.status_code == 200
        assert 'form' in response.context


@pytest.mark.django_db
class TestLogin:
    """Test user login."""
    
    def test_login_success(self, client, test_user):
        """Test successful login."""
        url = reverse('login')
        data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        
        response = client.post(url, data)
        
        # Should redirect after successful login
        assert response.status_code == 302
        
        # User should be logged in
        assert '_auth_user_id' in client.session
        assert int(client.session['_auth_user_id']) == test_user.id
    
    def test_login_invalid_credentials(self, client, test_user):
        """Test login with invalid credentials."""
        url = reverse('login')
        data = {
            'username': 'testuser',
            'password': 'wrongpassword'
        }
        
        response = client.post(url, data)
        
        # Should not redirect (login failed)
        assert response.status_code == 200
        
        # User should not be logged in
        assert '_auth_user_id' not in client.session
    
    def test_login_nonexistent_user(self, client):
        """Test login with non-existent user."""
        url = reverse('login')
        data = {
            'username': 'nonexistent',
            'password': 'somepassword'
        }
        
        response = client.post(url, data)
        
        # Should not redirect (login failed)
        assert response.status_code == 200
        
        # User should not be logged in
        assert '_auth_user_id' not in client.session
    
    def test_login_get_request(self, client):
        """Test GET request to login page."""
        url = reverse('login')
        response = client.get(url)
        
        assert response.status_code == 200


@pytest.mark.django_db
class TestLogout:
    """Test user logout."""
    
    def test_logout_authenticated_user(self, authenticated_client):
        """Test logout for authenticated user."""
        url = reverse('logout')
        response = authenticated_client.get(url)
        
        # Should redirect after logout
        assert response.status_code == 302
        
        # User should be logged out
        assert '_auth_user_id' not in authenticated_client.session
    
    def test_logout_post_request(self, authenticated_client):
        """Test logout with POST request."""
        url = reverse('logout')
        response = authenticated_client.post(url)
        
        # Should redirect after logout
        assert response.status_code == 302
        
        # User should be logged out
        assert '_auth_user_id' not in authenticated_client.session


@pytest.mark.django_db
class TestProtectedViews:
    """Test that protected views require authentication."""
    
    def test_cart_requires_login(self, client):
        """Test that cart view requires login."""
        url = reverse('cart')
        response = client.get(url)
        
        # Should redirect to login
        assert response.status_code == 302
        assert '/auth/login/' in response.url
    
    def test_checkout_requires_login(self, client):
        """Test that checkout view requires login."""
        url = reverse('checkout')
        response = client.get(url)
        
        # Should redirect to login
        assert response.status_code == 302
        assert '/auth/login/' in response.url
    
    def test_authenticated_user_can_access_cart(self, authenticated_client):
        """Test that authenticated user can access cart."""
        url = reverse('cart')
        response = authenticated_client.get(url)
        
        # Should not redirect
        assert response.status_code == 200
