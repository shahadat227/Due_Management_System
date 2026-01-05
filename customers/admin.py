from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'phone',
        'email',
        'created_at',
        'due_amount', 
    )
    search_fields = ('name', 'phone', 'email')
    list_filter = ('created_at',)

    def due_amount(self, obj):
        return obj.get_due_amount()

    due_amount.short_description = 'Due Amount'
