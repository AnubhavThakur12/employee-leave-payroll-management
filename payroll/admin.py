
from django.contrib import admin
from .models import Payroll


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = (
        'employee',
        'month',
        'year',
        'basic_salary',
        'bonus',
        'deductions',
        'net_salary',
        'paid'
    )

    list_filter = ('month', 'year', 'paid')
    search_fields = ('employee__full_name', 'employee__employee_id')
