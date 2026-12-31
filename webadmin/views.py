from django.shortcuts import render
from customer.models import Customer
from orders.models import Order


def dashboard(request):

    total_customers = Customer.objects.count()
    total_orders = Order.objects.count()

    pending_orders = Order.objects.filter(
        status='Pending'
    ).count()

    completed_orders = Order.objects.filter(
        status='Completed'
    ).count()

    context = {
        'total_customers': total_customers,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'completed_orders': completed_orders,
    }

    return render(request, 'dashboard.html', context)