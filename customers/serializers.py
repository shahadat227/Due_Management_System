from rest_framework import serializers
from .models import Customer


class CustomerSerializer(serializers.ModelSerializer):
    due_amount = serializers.SerializerMethodField()

    class Meta:
        model = Customer
        fields = [
            'id', 'name', 'address', 'phone', 'email', 'created_at', 'due_amount'
        ]

    def get_due_amount(self, obj):
        return obj.get_due_amount()
