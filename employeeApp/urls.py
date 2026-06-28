from django.urls import path
from .views import *

urlpatterns = [
    path('', SalaryReportPage, name='salaryReport'),
    path('designation/', DsignationPage, name = 'designation'),
    path('employee/', EmployeePage, name = 'employee'),
]

