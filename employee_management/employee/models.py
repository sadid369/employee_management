from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    designation = models.CharField(max_length=100, null=True, blank=True)
    joining_date = models.DateField(null=True, blank=True) 
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    house_rent_allowance = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    hra_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, default=20.00)
    dearness_allowance = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    da_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, default=10.00)
    travel_allowance = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    ta_percentage = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, default=5.00)
    overtime_allowance = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    gross_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)