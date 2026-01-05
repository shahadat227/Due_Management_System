from django.contrib import admin
from .models import Purchase, Payment


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'amount', 'date', 'admin')
    search_fields = ('customer__name',)
    list_filter = ('date', 'admin')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'amount', 'method', 'status', 'date')
    search_fields = ('customer__name', 'transaction_id')
    list_filter = ('method', 'status', 'date')
