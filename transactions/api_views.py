from rest_framework import generics, permissions
from .models import Purchase, Payment
from .serializers import PurchaseSerializer, PaymentSerializer


class PurchaseCreateAPI(generics.CreateAPIView):
    queryset = Purchase.objects.all()
    serializer_class = PurchaseSerializer
    permission_classes = [permissions.IsAuthenticated]


class PaymentCreateAPI(generics.CreateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]
