from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.db.models import Sum
from customers.models import Customer
from .models import Purchase, Payment 
from .forms import PurchaseForm, PaymentForm
from datetime import datetime


@login_required
def create_purchase(request):
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('purchase_create')
    else:
        form = PurchaseForm()

    return render(request, 'transactions/purchase_form.html', {'form': form})

@login_required
def create_payment(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('payment_create')
    else:
        form = PaymentForm()

    return render(request, 'transactions/payment_form.html', {'form': form})



@login_required
def monthly_due_report(request):
    month = request.GET.get('month')
    year = request.GET.get('year')

    report_data = []
    grand_total_due = 0

    if month and year:
        for customer in Customer.objects.all():
            total_purchase = (
                Purchase.objects.filter(
                    customer=customer,
                    date__month=month,
                    date__year=year
                ).aggregate(total=Sum('amount'))['total'] or 0
            )

            total_payment = (
                Payment.objects.filter(
                    customer=customer,
                    status='success',
                    date__month=month,
                    date__year=year
                ).aggregate(total=Sum('amount'))['total'] or 0
            )

            due = total_purchase - total_payment

            if due > 0:
                report_data.append({
                    'customer': customer,
                    'due': due
                })
                grand_total_due += due

    context = {
        'report_data': report_data,
        'grand_total_due': grand_total_due,
        'month': month,
        'year': year,
    }

    return render(request, 'transactions/monthly_due_report.html', context)
