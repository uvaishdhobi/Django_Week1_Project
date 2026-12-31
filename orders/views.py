from django.shortcuts import render, redirect, get_object_or_404
from .models import Order


def order_list(request):
    orders = Order.objects.all()

    return render(request, 'order_list.html', {
        'orders': orders
    })

def edit_order(request, id):
    order = get_object_or_404(Order, id=id)

    if request.method == 'POST':
        order.product_name = request.POST.get('product_name')
        order.quantity = request.POST.get('quantity')
        order.price = request.POST.get('price')
        order.status = request.POST.get('status')

        order.save()

        return redirect('order_list')

    return render(request, 'edit_order.html', {
        'order': order
    })

def delete_order(request, id):
    order = get_object_or_404(Order, id=id)

    if request.method == 'POST':
        order.delete()
        return redirect('order_list')

    return render(request, 'delete_order.html', {
        'order': order
    })