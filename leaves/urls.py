
from django.urls import path
from . import views

urlpatterns = [
    path('', views.leave_list, name='leave_list'),
    path('apply/', views.apply_leave, name='apply_leave'),
    path('update/<int:leave_id>/<str:status>/',
         views.update_leave_status,
         name='update_leave_status'),
    path(
    'employee-apply/',
    views.employee_apply_leave,
    name='employee_apply_leave'
),
]
