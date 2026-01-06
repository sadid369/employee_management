from urllib import request
from django.shortcuts import render
from .models import Employee
# Create your views here.
def house_rent_allowance(basic_salary, hra_percentage=20.00):
    return basic_salary * (hra_percentage / 100)
def dearness_allowance(basic_salary, da_percentage=10.00):
    return basic_salary * (da_percentage / 100)
def travel_allowance(basic_salary, ta_percentage=5.00):
    return basic_salary * (ta_percentage / 100)
def overtime_allowance_calculation(hours_worked, rate_per_hour):
    return hours_worked * rate_per_hour
def employee_list(request):
    employees = Employee.objects.all()
    context = {'employees': employees}
    return render(request, 'employee_list.html', context   )

def employee_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        designation = request.POST.get('designation')
        joining_date = request.POST.get('joining_date')
        basic_salary = request.POST.get('basic_salary')
        hra_percentage = request.POST.get('hra_percentage')
        da_percentage = request.POST.get('da_percentage')
        ta_percentage = request.POST.get('ta_percentage')
        hra = house_rent_allowance(float(basic_salary), float(hra_percentage))
        da = dearness_allowance(float(basic_salary), float(da_percentage))
        ta = travel_allowance(float(basic_salary), float(ta_percentage))
        overtime_hours = request.POST.get('overtime_allowance')
        overtime_rate = 0 
        overtime = overtime_allowance_calculation(float(overtime_hours), float(overtime_rate))
        gross_salary = (
            float(basic_salary) + float(hra) +
            float(da) + float(ta) +
            float(overtime)
        )

        Employee.objects.create(
            name=name,
            designation=designation,
            joining_date=joining_date,
            basic_salary=basic_salary,
            house_rent_allowance=hra,
            hra_percentage=hra_percentage,
            dearness_allowance=da,
            da_percentage=da_percentage,
            travel_allowance=ta,
            ta_percentage=ta_percentage,
            overtime_allowance=overtime,
            gross_salary=gross_salary
        )
        employees = Employee.objects.all()  # Fetch all employees
        return render(request, 'employee_list.html', {'employees': employees})
    return render(request, 'employee_create.html')
def employee_update(request, employee_id):
    return render(request, 'employee_update.html', {'employee_id': employee_id})

def employee_delete(request, employee_id):
    return render(request, 'employee_delete.html', {'employee_id': employee_id})

