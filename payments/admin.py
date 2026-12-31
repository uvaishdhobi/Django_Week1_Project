from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'order',
        'amount',
        'payment_method',
        'status',
        'payment_date',
    )

    list_filter = (
        'payment_method',
        'status',
    )

    search_fields = (
        'order__product_name',
    )