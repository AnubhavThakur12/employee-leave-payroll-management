
from django.db import models
from employees.models import Employee


class Payroll(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='payroll_records'
    )

    month = models.CharField(max_length=20)
    year = models.PositiveIntegerField()

    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    bonus = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    deductions = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    net_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    paid = models.BooleanField(default=False)

    class Meta:
     constraints = [
        models.UniqueConstraint(
            fields=['employee', 'month', 'year'],
            name='unique_employee_monthly_payroll'
        )
    ]

    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_net_salary(self):
        return self.basic_salary + self.bonus - self.deductions

    def save(self, *args, **kwargs):
        self.net_salary = self.calculate_net_salary()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.employee.full_name} - {self.month} {self.year}"
