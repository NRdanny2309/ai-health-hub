"""Payment views for mock payment processing."""
from django.views import View
from django.http import JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.db import transaction
from decimal import Decimal, InvalidOperation
import uuid
import logging
from datetime import datetime

from .models import Payment
from medicine_store.models import Order

logger = logging.getLogger(__name__)


class MockPaymentView(LoginRequiredMixin, View):
    """
    Mock payment endpoint for testing checkout flow.
    
    Deterministic behavior:
    - If last digit of amount cents is even → success
    - If last digit of amount cents is odd → failure
    
    This allows for predictable testing.
    """
    
    def post(self, request):
        """Process mock payment."""
        try:
            # Parse request data
            import json
            data = json.loads(request.body)
            
            amount = data.get('amount')
            method = data.get('method', 'card')
            card_number = data.get('card_number', '')
            order_id = data.get('order_id')
            
            # Validate amount
            if not amount:
                return JsonResponse({
                    'success': False,
                    'error': 'Amount is required'
                }, status=400)
            
            try:
                amount = Decimal(str(amount))
                if amount <= 0:
                    raise ValueError("Amount must be positive")
            except (InvalidOperation, ValueError) as e:
                return JsonResponse({
                    'success': False,
                    'error': 'Invalid amount'
                }, status=400)
            
            # Validate order if provided
            order = None
            if order_id:
                try:
                    order = Order.objects.get(id=order_id, user=request.user)
                except Order.DoesNotExist:
                    return JsonResponse({
                        'success': False,
                        'error': 'Order not found'
                    }, status=404)
            
            # Extract last 4 digits of card
            card_last4 = card_number[-4:] if len(card_number) >= 4 else '0000'
            
            # Generate transaction ID
            txn_id = f"TXN{uuid.uuid4().hex[:12].upper()}"
            
            # Deterministic success/failure based on amount
            # If last digit of cents is even → success, odd → failure
            cents = int((amount * 100) % 10)
            is_success = (cents % 2 == 0)
            
            with transaction.atomic():
                # Create payment record
                payment = Payment.objects.create(
                    user=request.user,
                    order=order,
                    amount=amount,
                    method=method,
                    card_last4=card_last4,
                    status='paid' if is_success else 'failed',
                    txn_id=txn_id,
                    error_message='' if is_success else 'Payment declined by bank (mock)'
                )
                
                # Update order status if payment successful
                if is_success and order:
                    order.status = 'processing'
                    order.stripe_payment_intent_id = txn_id
                    order.save()
                
                logger.info(f"Payment {txn_id} - Status: {payment.status} - Amount: {amount}")
                
                if is_success:
                    return JsonResponse({
                        'success': True,
                        'txn_id': txn_id,
                        'status': 'paid',
                        'amount': str(amount),
                        'timestamp': payment.created_at.isoformat(),
                        'message': 'Payment processed successfully'
                    })
                else:
                    return JsonResponse({
                        'success': False,
                        'txn_id': txn_id,
                        'status': 'failed',
                        'error': payment.error_message,
                        'timestamp': payment.created_at.isoformat()
                    }, status=402)
        
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'error': 'Invalid JSON data'
            }, status=400)
        
        except Exception as e:
            logger.error(f"Payment processing error: {str(e)}", exc_info=True)
            return JsonResponse({
                'success': False,
                'error': 'Internal server error'
            }, status=500)


class PaymentStatusView(LoginRequiredMixin, View):
    """Check payment status by transaction ID."""
    
    def get(self, request, txn_id):
        """Get payment status."""
        try:
            payment = Payment.objects.get(txn_id=txn_id, user=request.user)
            
            return JsonResponse({
                'success': True,
                'txn_id': payment.txn_id,
                'status': payment.status,
                'amount': str(payment.amount),
                'method': payment.method,
                'created_at': payment.created_at.isoformat(),
                'order_id': payment.order.id if payment.order else None
            })
        
        except Payment.DoesNotExist:
            return JsonResponse({
                'success': False,
                'error': 'Payment not found'
            }, status=404)
        
        except Exception as e:
            logger.error(f"Error fetching payment status: {str(e)}", exc_info=True)
            return JsonResponse({
                'success': False,
                'error': 'Internal server error'
            }, status=500)
