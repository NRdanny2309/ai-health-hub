"""Admin configuration for payments app."""
from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin interface for Payment model."""
    
    list_display = ['txn_id', 'user', 'amount', 'method', 'status', 'created_at']
    list_filter = ['status', 'method', 'created_at']
    search_fields = ['txn_id', 'user__username', 'user__email']
    readonly_fields = ['id', 'txn_id', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Payment Information', {
            'fields': ('id', 'txn_id', 'user', 'order', 'amount', 'method')
        }),
        ('Status', {
            'fields': ('status', 'error_message')
        }),
        ('Card Details', {
            'fields': ('card_last4',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
