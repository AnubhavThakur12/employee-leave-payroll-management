
from django.urls import path
from . import views

urlpatterns = [
    path('', views.payroll_list, name='payroll_list'),
    path('add/', views.add_payroll, name='add_payroll'),
    path('mark-paid/<int:payroll_id>/', views.mark_paid, name='mark_paid'),
]
