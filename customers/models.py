from django.db import models
from django.db.models import Sum


class Customer(models.Model):
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def get_due_amount(self):
        """
        Calculate due amount for the customer:
        Due = Total Purchases - Total Successful Payments
        """
        # Import inside method to avoid circular imports
        from transactions.models import Purchase, Payment

        total_purchase = (
            Purchase.objects
            .filter(customer=self)
            .aggregate(total=Sum('amount'))['total'] or 0
        )

        total_payment = (
            Payment.objects
            .filter(customer=self, status='success')
            .aggregate(total=Sum('amount'))['total'] or 0
        )

        return total_purchase - total_payment
