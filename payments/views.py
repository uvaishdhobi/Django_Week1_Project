from django.shortcuts import render, redirect, get_object_or_404
from .models import Payment


def payment_list(request):
    payments = Payment.objects.select_related('order').all()

    return render(request, 'payment_list.html', {
        'payments': payments
    })

def edit_payment(request, id):
    payment = get_object_or_404(Payment, id=id)

    if request.method == 'POST':
        payment.amount = request.POST.get('amount')
        payment.payment_method = request.POST.get('payment_method')
        payment.status = request.POST.get('status')

        payment.save()

        return redirect('payment_list')

    return render(request, 'edit_payment.html', {
        'payment': payment
    })

def delete_payment(request, id):
    payment = get_object_or_404(Payment, id=id)

    if request.method == 'POST':
        payment.delete()
        return redirect('payment_list')

    return render(request, 'delete_payment.html', {
        'payment': payment
    })