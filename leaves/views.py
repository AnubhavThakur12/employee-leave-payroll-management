
from django.shortcuts import render, redirect, get_object_or_404
from .models import Leave
from django.contrib.auth.decorators import login_required
from employees.models import Employee
from employees.decorators import staff_required
from datetime import date

@login_required
@staff_required
def leave_list(request):
    leaves = Leave.objects.select_related('employee').all().order_by('-applied_at')

    return render(request, 'leaves/leave_list.html', {
        'leaves': leaves
    })

@login_required
@staff_required
def apply_leave(request):
    employees = Employee.objects.all()

    if request.method == 'POST':
        Leave.objects.create(
            employee_id=request.POST.get('employee'),
            leave_type=request.POST.get('leave_type'),
            start_date=request.POST.get('start_date'),
            end_date=request.POST.get('end_date'),
            reason=request.POST.get('reason')
        )
        return redirect('leave_list')

    return render(request, 'leaves/leave_form.html', {
        'employees': employees
    })

@login_required
@staff_required
def update_leave_status(request, leave_id, status):
    leave = get_object_or_404(Leave, id=leave_id)

    if request.method == 'POST' and status in ['Approved', 'Rejected']:
        leave.status = status
        leave.save()

    return redirect('leave_list')

@login_required
def employee_apply_leave(request):

    if request.user.is_staff:
        return redirect('leave_list')

    try:
        employee = request.user.employee_profile
    except Employee.DoesNotExist:
        return render(request, 'employees/no_profile.html')

    error = None

    if request.method == 'POST':

        leave_type = request.POST.get('leave_type')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        reason = request.POST.get('reason')

        valid_types = ['Casual', 'Sick', 'Earned']

        try:
            start = date.fromisoformat(start_date)
            end = date.fromisoformat(end_date)

            if leave_type not in valid_types:
                raise ValueError

            if start < date.today():
                error = "Start date cannot be in the past."

            elif end < start:
                error = "End date cannot be before start date."

            elif not reason or not reason.strip():
                error = "Please enter a reason for leave."

            else:
                Leave.objects.create(
                    employee=employee,
                    leave_type=leave_type,
                    start_date=start,
                    end_date=end,
                    reason=reason.strip()
                )

                return redirect('employee_portal')

        except (ValueError, TypeError):
            error = "Please enter valid leave information."

    return render(request, 'leaves/employee_leave_form.html', {
        'error': error
    })

