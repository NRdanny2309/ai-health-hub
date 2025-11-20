from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import JsonResponse
from django.db import transaction
from decimal import Decimal
import json
from .models import Medicine, CartItem, Order, OrderItem

class MedicineStoreView(View):
    def get(self, request):
        category = request.GET.get('category', '')
        search = request.GET.get('search', '')
        
        medicines = Medicine.objects.all()
        
        if category:
            medicines = medicines.filter(category=category)
        
        if search:
            medicines = medicines.filter(name__icontains=search)
        
        categories = Medicine.objects.values_list('category', flat=True).distinct()
        
        # Get cart count for authenticated users
        cart_count = 0
        if request.user.is_authenticated:
            cart_count = CartItem.objects.filter(user=request.user).count()
        
        return render(request, 'medicine_store_frontend.html', {
            'medicines': medicines,
            'categories': categories,
            'selected_category': category,
            'search_query': search,
            'cart_count': cart_count
        })

class AddToCartView(LoginRequiredMixin, View):
    def post(self, request):
        medicine_id = request.POST.get('medicine_id')
        quantity = int(request.POST.get('quantity', 1))
        
        try:
            medicine = get_object_or_404(Medicine, id=medicine_id)
            
            if quantity > medicine.stock:
                messages.error(request, f'Only {medicine.stock} items available in stock.')
                return redirect('medicine_store')
            
            cart_item, created = CartItem.objects.get_or_create(
                user=request.user,
                medicine=medicine,
                defaults={'quantity': quantity}
            )
            
            if not created:
                cart_item.quantity += quantity
                if cart_item.quantity > medicine.stock:
                    cart_item.quantity = medicine.stock
                    messages.warning(request, f'Quantity adjusted to available stock ({medicine.stock})')
                cart_item.save()
            
            messages.success(request, f'{medicine.name} added to cart!')
            
        except Exception as e:
            messages.error(request, 'Error adding item to cart.')
        
        return redirect('medicine_store')

class CartView(LoginRequiredMixin, View):
    def get(self, request):
        cart_items = CartItem.objects.filter(user=request.user).select_related('medicine')
        total = sum(item.total_price for item in cart_items)
        
        return render(request, 'cart.html', {
            'cart_items': cart_items,
            'total': total
        })
    
    def post(self, request):
        action = request.POST.get('action')
        item_id = request.POST.get('item_id')
        
        if action == 'update':
            quantity = int(request.POST.get('quantity', 1))
            cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
            
            if quantity <= 0:
                cart_item.delete()
                messages.success(request, 'Item removed from cart.')
            elif quantity > cart_item.medicine.stock:
                messages.error(request, f'Only {cart_item.medicine.stock} items available.')
            else:
                cart_item.quantity = quantity
                cart_item.save()
                messages.success(request, 'Cart updated.')
        
        elif action == 'remove':
            cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
            cart_item.delete()
            messages.success(request, 'Item removed from cart.')
        
        return redirect('cart')

class CheckoutView(View):
    def get(self, request):
        # Frontend-only checkout - no authentication required
        return render(request, 'checkout.html')
    
class CheckoutViewOld(LoginRequiredMixin, View):
    def get(self, request):
        cart_items = CartItem.objects.filter(user=request.user).select_related('medicine')
        
        if not cart_items:
            messages.error(request, 'Your cart is empty.')
            return redirect('cart')
        
        total = sum(item.total_price for item in cart_items)
        
        return render(request, 'checkout_with_payment.html', {
            'cart_items': cart_items,
            'total': total
        })
    
    def post(self, request):
        cart_items = CartItem.objects.filter(user=request.user).select_related('medicine')
        
        if not cart_items:
            messages.error(request, 'Your cart is empty.')
            return redirect('cart')
        
        shipping_address = request.POST.get('shipping_address', '').strip()
        payment_method = request.POST.get('payment_method', 'card')
        
        if not shipping_address:
            messages.error(request, 'Please provide a shipping address.')
            return self.get(request)
        
        try:
            with transaction.atomic():
                # Calculate total (including shipping)
                subtotal = sum(item.total_price for item in cart_items)
                shipping_cost = Decimal('50.00')  # ₹50 shipping
                total = subtotal + shipping_cost
                
                # Create order
                order = Order.objects.create(
                    user=request.user,
                    total=total,
                    shipping_address=shipping_address,
                    payment_method=payment_method
                )
                
                # Create order items and update stock
                for cart_item in cart_items:
                    if cart_item.quantity > cart_item.medicine.stock:
                        raise Exception(f'Insufficient stock for {cart_item.medicine.name}')
                    
                    OrderItem.objects.create(
                        order=order,
                        medicine=cart_item.medicine,
                        quantity=cart_item.quantity,
                        price=cart_item.medicine.price
                    )
                    
                    # Update stock
                    cart_item.medicine.stock -= cart_item.quantity
                    cart_item.medicine.save()
                
                # Clear cart
                cart_items.delete()
                
                messages.success(request, f'Order #{order.id} placed successfully!')
                return redirect('order_confirmation', order_id=order.id)
                
        except Exception as e:
            messages.error(request, f'Error processing order: {str(e)}')
            return self.get(request)

class OrderConfirmationView(LoginRequiredMixin, View):
    def get(self, request, order_id):
        order = get_object_or_404(Order, id=order_id, user=request.user)
        return render(request, 'order_confirmation.html', {'order': order})

class OrderHistoryView(LoginRequiredMixin, View):
    def get(self, request):
        orders = Order.objects.filter(user=request.user).order_by('-created_at')
        return render(request, 'order_history.html', {'orders': orders})