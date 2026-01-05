from django.urls import path
from .views import create_purchase, create_payment, monthly_due_report

urlpatterns = [
    path('purchase/create/', create_purchase, name='purchase_create'),
    path('payment/create/', create_payment, name='payment_create'),
    path('reports/monthly-due/', monthly_due_report, name='monthly_due_report'),
]
