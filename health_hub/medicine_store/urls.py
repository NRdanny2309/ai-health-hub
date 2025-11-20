from django.urls import path
from .views import (
    MedicineStoreView, AddToCartView, CartView, 
    CheckoutView, OrderConfirmationView, OrderHistoryView
)

urlpatterns = [
    path('', MedicineStoreView.as_view(), name='medicine_store'),
    path('add-to-cart/', AddToCartView.as_view(), name='add_to_cart'),
    path('cart/', CartView.as_view(), name='cart'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('order-confirmation/<int:order_id>/', OrderConfirmationView.as_view(), name='order_confirmation'),
    path('order-history/', OrderHistoryView.as_view(), name='order_history'),
]