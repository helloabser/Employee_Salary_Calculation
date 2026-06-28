from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages

def SalaryReportPage(request):
    data = EmployeeModel.objects.all()
    cont = {'data': data }
    return render(request, 'pages/salaryReport.html', cont)    

def DsignationPage(request):
    if request.method == 'POST':
        designation = request.POST.get('designation')
        
        des_exist = DesignationModel.objects.filter(designation=designation).exists()
        if des_exist:
            messages.error(request, 'Already Exist')
            return redirect('designation')
        else:
            DesignationModel.objects.create(
                designation = designation
            )
            messages.success(request, 'Successfully Added')
            return redirect('designation')
    data = DesignationModel.objects.all()
    cont={'data': data}
    return render(request, 'pages/designation.html', cont)

def EmployeePage(request):
    data = DesignationModel.objects.all()
    if request.method == 'POST':
        designation = request.POST.get('designation')
        name = request.POST.get('name')
        basic_salary = float(request.POST.get('basic_salary', 0))
        hra = float(request.POST.get('hra', 0))
        da = float(request.POST.get('da', 0))
        ta = float(request.POST.get('ta', 0))
        bonus = float(request.POST.get('bonus', 0))
        overtime = float(request.POST.get('overtime', 0))
        
        f_hra = (hra/100)*basic_salary
        f_da = (da/100)*basic_salary
        f_ta = (ta/100)*basic_salary
        bonus = bonus
        f_overtime = overtime * 100
        
        gross_salary = basic_salary + f_hra + f_da + f_ta + bonus + f_overtime
        
        EmployeeModel.objects.create(
            designation_id = designation,
            name = name,
            basic_salary = basic_salary,
            hra = hra,
            da = da,
            ta = ta,
            bonus = bonus,
            overtime = overtime,
            gross_salary = gross_salary,
            )
        messages.success(request, 'Successfully Calculated')
        return redirect('salaryReport')
    cont= {'data': data}
    return render(request, 'pages/employee.html', cont)


        
