from students.models import *
from employees.models import *
from rest_framework import serializers

class StudentsSerializer(serializers.ModelSerializer):
    class Meta:
        model=Student
        fields="__all__"
        
class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model=Employees
        fields="__all__"