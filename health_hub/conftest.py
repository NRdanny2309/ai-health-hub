"""Pytest configuration and fixtures."""
import pytest
from django.contrib.auth.models import User
from medicine_store.models import Medicine, Order, CartItem
from report_analyzer.models import MedicalReport
from payments.models import Payment


@pytest.fixture
def test_user(db):
    """Create a test user."""
    return User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123',
        first_name='Test',
        last_name='User'
    )


@pytest.fixture
def test_medicine(db):
    """Create a test medicine."""
    return Medicine.objects.create(
        name='Test Medicine',
        description='Test description',
        price=100.00,
        stock=50,
        category='General'
    )


@pytest.fixture
def test_cart_item(db, test_user, test_medicine):
    """Create a test cart item."""
    return CartItem.objects.create(
        user=test_user,
        medicine=test_medicine,
        quantity=2
    )


@pytest.fixture
def test_order(db, test_user):
    """Create a test order."""
    return Order.objects.create(
        user=test_user,
        total=250.00,
        shipping_address='123 Test St, Test City',
        payment_method='card',
        status='pending'
    )


@pytest.fixture
def authenticated_client(client, test_user):
    """Return an authenticated client."""
    client.force_login(test_user)
    return client
