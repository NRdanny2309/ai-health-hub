"""Tests for payments app."""
import pytest
import json
from decimal import Decimal
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Payment
from medicine_store.models import Order


@pytest.mark.django_db
class TestMockPaymentView:
    """Test mock payment endpoint."""
    
    def test_payment_success_even_amount(self, authenticated_client, test_order):
        """Test successful payment with even last digit."""
        url = reverse('payments:mock_pay')
        data = {
            'amount': '100.00',  # Last digit 0 (even) → success
            'method': 'card',
            'card_number': '1234567890123456',
            'order_id': test_order.id
        }
        
        response = authenticated_client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data['success'] is True
        assert response_data['status'] == 'paid'
        assert 'txn_id' in response_data
        
        # Verify payment record created
        payment = Payment.objects.get(txn_id=response_data['txn_id'])
        assert payment.status == 'paid'
        assert payment.amount == Decimal('100.00')
        assert payment.order == test_order
        
        # Verify order updated
        test_order.refresh_from_db()
        assert test_order.status == 'processing'
    
    def test_payment_failure_odd_amount(self, authenticated_client, test_order):
        """Test failed payment with odd last digit."""
        url = reverse('payments:mock_pay')
        data = {
            'amount': '100.01',  # Last digit 1 (odd) → failure
            'method': 'card',
            'card_number': '1234567890123456',
            'order_id': test_order.id
        }
        
        response = authenticated_client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 402
        response_data = response.json()
        assert response_data['success'] is False
        assert response_data['status'] == 'failed'
        assert 'error' in response_data
        
        # Verify payment record created with failed status
        payment = Payment.objects.get(txn_id=response_data['txn_id'])
        assert payment.status == 'failed'
    
    def test_payment_requires_authentication(self, client):
        """Test that payment endpoint requires authentication."""
        url = reverse('payments:mock_pay')
        data = {
            'amount': '100.00',
            'method': 'card',
            'card_number': '1234567890123456'
        }
        
        response = client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        
        # Should redirect to login
        assert response.status_code == 302
        assert '/auth/login/' in response.url
    
    def test_payment_invalid_amount(self, authenticated_client):
        """Test payment with invalid amount."""
        url = reverse('payments:mock_pay')
        data = {
            'amount': '-50.00',
            'method': 'card',
            'card_number': '1234567890123456'
        }
        
        response = authenticated_client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        response_data = response.json()
        assert response_data['success'] is False
        assert 'error' in response_data
    
    def test_payment_missing_amount(self, authenticated_client):
        """Test payment without amount."""
        url = reverse('payments:mock_pay')
        data = {
            'method': 'card',
            'card_number': '1234567890123456'
        }
        
        response = authenticated_client.post(
            url,
            data=json.dumps(data),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        response_data = response.json()
        assert response_data['success'] is False


@pytest.mark.django_db
class TestPaymentStatusView:
    """Test payment status endpoint."""
    
    def test_get_payment_status(self, authenticated_client, test_user, test_order):
        """Test retrieving payment status."""
        # Create a payment
        payment = Payment.objects.create(
            user=test_user,
            order=test_order,
            amount=Decimal('100.00'),
            method='card',
            card_last4='1234',
            status='paid',
            txn_id='TEST123456'
        )
        
        url = reverse('payments:payment_status', kwargs={'txn_id': payment.txn_id})
        response = authenticated_client.get(url)
        
        assert response.status_code == 200
        response_data = response.json()
        assert response_data['success'] is True
        assert response_data['txn_id'] == payment.txn_id
        assert response_data['status'] == 'paid'
        assert response_data['order_id'] == test_order.id
    
    def test_payment_status_not_found(self, authenticated_client):
        """Test payment status for non-existent transaction."""
        url = reverse('payments:payment_status', kwargs={'txn_id': 'NONEXISTENT'})
        response = authenticated_client.get(url)
        
        assert response.status_code == 404
        response_data = response.json()
        assert response_data['success'] is False


@pytest.mark.django_db
class TestPaymentModel:
    """Test Payment model."""
    
    def test_payment_creation(self, test_user, test_order):
        """Test creating a payment record."""
        payment = Payment.objects.create(
            user=test_user,
            order=test_order,
            amount=Decimal('150.00'),
            method='upi',
            card_last4='',
            status='paid',
            txn_id='UPI123456'
        )
        
        assert payment.user == test_user
        assert payment.order == test_order
        assert payment.amount == Decimal('150.00')
        assert payment.is_successful is True
    
    def test_payment_string_representation(self, test_user):
        """Test payment string representation."""
        payment = Payment.objects.create(
            user=test_user,
            amount=Decimal('100.00'),
            method='card',
            status='paid',
            txn_id='TEST789'
        )
        
        assert str(payment) == 'Payment TEST789 - paid'
