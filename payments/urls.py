from django.urls import path
from . import views

urlpatterns = [
    path('', views.payment_list, name='payment_list'),
    path('edit/<int:id>/', views.edit_payment, name='edit_payment'),
    path('delete/<int:id>/', views.delete_payment, name='delete_payment'),
]