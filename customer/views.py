from django.shortcuts import render, redirect
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Customer

def customer_list(request):

    search = request.GET.get('search', '')

    customers = Customer.objects.all()

    if search:
        customers = customers.filter(
            Q(name__icontains=search) |
            Q(email__icontains=search)
        )

    paginator = Paginator(customers, 5)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'customer_list.html', {
        'customers': page_obj,
        'page_obj': page_obj,
        'search': search
    })

def add_customer(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        Customer.objects.create(
            name=name,
            email=email,
            phone=phone,
            address=address
        )

        return redirect('customer_list')

    return render(request, 'add_customer.html')

def edit_customer(request, id):

    customer = Customer.objects.get(id=id)

    if request.method == 'POST':

        customer.name = request.POST.get('name')
        customer.email = request.POST.get('email')
        customer.phone = request.POST.get('phone')
        customer.address = request.POST.get('address')

        customer.save()

        return redirect('customer_list')

    return render(request, 'edit_customer.html', {
        'customer': customer
    })

def delete_customer(request, id):

    customer = Customer.objects.get(id=id)

    if request.method == 'POST':
        customer.delete()
        return redirect('customer_list')

    return render(request, 'delete_customer.html', {
        'customer': customer
    })


def register(request):
    return render(request, 'register.html')


def login(request):
    return render(request, 'login.html')
