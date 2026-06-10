from django.db import models

# Create your models here.
class Employees(models.Model):
    employee_id=models.CharField(max_length=10)
    e_name=models.CharField(max_length=100)
    e_department=models.CharField(max_length=100)
    salary=models.BigIntegerField()
    
    def __str__(self):
        return self.e_name
    
