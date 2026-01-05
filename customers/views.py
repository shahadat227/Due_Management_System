from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from .models import Customer
from transactions.models import Purchase, Payment

@login_required
def customer_dashboard(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    purchases = Purchase.objects.filter(customer=customer).order_by('-date')
    payments = Payment.objects.filter(customer=customer).order_by('-date')

    context = {
        'customer': customer,
        'due_amount': customer.get_due_amount(),
        'purchases': purchases,
        'payments': payments,
    }

    return render(request, 'customers/dashboard.html', context)
