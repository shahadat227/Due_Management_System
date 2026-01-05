from django.urls import path
from .api_views import PurchaseCreateAPI, PaymentCreateAPI

urlpatterns = [
    path('purchase/', PurchaseCreateAPI.as_view(), name='api_purchase'),
    path('payment/', PaymentCreateAPI.as_view(), name='api_payment'),
]
