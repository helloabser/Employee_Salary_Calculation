from django.db import models

class DesignationModel(models.Model):
    designation = models.CharField(max_length=250, null=True)

    def __str__(self):
        return self.designation
    

class EmployeeModel(models.Model):
    designation = models.ForeignKey(DesignationModel, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=200, null = True)
    basic_salary = models.FloatField(null=True)
    hra = models.FloatField(blank=True, default = 0)
    da= models.FloatField(blank=True, default=0)
    ta= models.FloatField(blank=True, default=0)
    bonus= models.FloatField(blank=True, default=0)
    overtime= models.FloatField(blank=True, default=0)
    gross_salary= models.FloatField(blank=True, default=0)

    def __str__(self):
        return self.name

