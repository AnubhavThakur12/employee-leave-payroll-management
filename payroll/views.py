
from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import Payroll
from django.contrib import messages
from django.db import IntegrityError, transaction
from django.contrib.auth.decorators import login_required
from employees.models import Employee
from decimal import Decimal, InvalidOperation
from employees.decorators import staff_required

@login_required
@staff_required
def payroll_list(request):
    payrolls = Payroll.objects.select_related('employee').all().order_by('-year', '-id')

    total_payroll = Payroll.objects.aggregate(
        total=Sum('net_salary')
    )['total'] or 0

    paid_payroll = payrolls.filter(paid=True).aggregate(
        total=Sum('net_salary')
    )['total'] or 0

    pending_payroll = payrolls.filter(paid=False).aggregate(
        total=Sum('net_salary')
    )['total'] or 0

    context = {
        'payrolls': payrolls,
        'total_payroll': total_payroll,
        'paid_payroll': paid_payroll,
        'pending_payroll': pending_payroll,
    }

    return render(request, 'payroll/payroll_list.html', context)

@login_required
@staff_required

def add_payroll(request):
    employees = Employee.objects.all()

    if request.method == 'POST':
        try:
            employee = Employee.objects.get(
                id=request.POST.get('employee')
            )

            bonus = Decimal(request.POST.get('bonus') or '0')
            deductions = Decimal(request.POST.get('deductions') or '0')

            if bonus < 0 or deductions < 0:
                raise ValueError("Amounts cannot be negative.")

            if deductions > employee.salary + bonus:
                raise ValueError("Deductions cannot exceed total salary.")

            with transaction.atomic():
                Payroll.objects.create(
                    employee=employee,
                    month=request.POST.get('month'),
                    year=int(request.POST.get('year')),
                    basic_salary=employee.salary,
                    bonus=bonus,
                    deductions=deductions,
                )

            messages.success(
                request,
                'Payroll generated successfully!'
            )

            return redirect('payroll_list')

        except IntegrityError:
            messages.error(
                request,
                'Payroll already exists for this employee, month and year.'
            )

        except Employee.DoesNotExist:
            messages.error(request, 'Employee not found.')

        except (ValueError, InvalidOperation):
            messages.error(
                request,
                'Please enter valid salary information.'
            )

    return render(request, 'payroll/payroll_form.html', {
        'employees': employees
    })


@login_required
@staff_required
def mark_paid(request, payroll_id):
    from django.shortcuts import get_object_or_404

    payroll = get_object_or_404(Payroll, id=payroll_id)

    if request.method == 'POST':
        payroll.paid = True
        payroll.save(update_fields=['paid'])

    return redirect('payroll_list')
