from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer',
        'product_name',
        'quantity',
        'price',
        'status',
        'order_date',
    )

    list_filter = ('status', 'order_date')

    search_fields = (
        'product_name',
        'customer__name',
    )