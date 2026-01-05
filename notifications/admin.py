from django.contrib import admin
from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'type', 'status', 'created_at')
    search_fields = ('customer__name', 'message')
    list_filter = ('type', 'status', 'created_at')
