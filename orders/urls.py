from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('edit/<int:id>/', views.edit_order, name='edit_order'),
    path('delete/<int:id>/', views.delete_order, name='delete_order'),
]