
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .models import Employee
from .decorators import staff_required
from leaves.models import Leave
from payroll.models import Payroll

@login_required
@staff_required
def dashboard(request):
    total_employees = Employee.objects.count()

    departments = Employee.objects.values(
        'department'
    ).distinct().count()

    context = {
        'total_employees': total_employees,
        'total_departments': departments,
    }

    return render(
        request,
        'employees/dashboard.html',
        context
    )

@login_required
@staff_required
def employee_list(request):
    query = request.GET.get('q', '')

    employees = Employee.objects.all().order_by('employee_id')

    if query:
        employees = employees.filter(
            Q(full_name__icontains=query) |
            Q(employee_id__icontains=query) |
            Q(department__icontains=query)
        )

    return render(
        request,
        'employees/employee_list.html',
        {
            'employees': employees,
            'query': query
        }
    )

@login_required
@staff_required
def add_employee(request):
    if request.method == 'POST':
        Employee.objects.create(
            employee_id=request.POST.get('employee_id'),
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            department=request.POST.get('department'),
            designation=request.POST.get('designation'),
            salary=request.POST.get('salary'),
            joining_date=request.POST.get('joining_date')
        )

        return redirect('employee_list')

    return render(
        request,
        'employees/employee_form.html'
    )

@login_required
@staff_required
def delete_employee(request, employee_id):
    employee = get_object_or_404(
        Employee,
        employee_id=employee_id
    )

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return redirect('employee_list')

@login_required
def employee_portal(request):

    if request.user.is_staff:
        return redirect('dashboard')

    try:
        employee = Employee.objects.get(user=request.user)
    except Employee.DoesNotExist:
        return render(request, 'employees/no_profile.html')

    leaves = Leave.objects.filter(
        employee=employee
    ).order_by('-applied_at')

    payrolls = Payroll.objects.filter(
        employee=employee
    ).order_by('-year', '-id')

    context = {
        'employee': employee,
        'leaves': leaves,
        'payrolls': payrolls,
    }

    return render(
        request,
        'employees/employee_portal.html',
        context
    )

