"""URL configuration for payments app."""
from django.urls import path
from .views import MockPaymentView, PaymentStatusView

app_name = 'payments'

urlpatterns = [
    path('mock-pay/', MockPaymentView.as_view(), name='mock_pay'),
    path('status/<str:txn_id>/', PaymentStatusView.as_view(), name='payment_status'),
]
