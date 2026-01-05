from django.urls import path
from .api_views import CustomerListCreateAPI, CustomerDetailAPI

urlpatterns = [
    path('', CustomerListCreateAPI.as_view(), name='api_customers'),
    path('<int:pk>/', CustomerDetailAPI.as_view(), name='api_customer_detail'),
]
