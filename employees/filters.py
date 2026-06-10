import django_filters
from .models import Employees

class EmployeeFilter(django_filters.FilterSet):
    #Filtering employees by department
    e_department=django_filters.CharFilter(field_name='e_department',lookup_expr='iexact')
    
    #Filtering employees by name (contains)
    e_name=django_filters.CharFilter(field_name='e_name',lookup_expr='icontains')
    
    #Filtering employees by range of primary key 
    #id=django_filters.RangeFilter(field_name="id",)
    
    #Filtering employees by their employee id range
    emp_id_min=django_filters.CharFilter(method='filter_by_emp_id_range',label='From EMP ID')
    emp_id_max=django_filters.CharFilter(method='filter_by_emp_id_range',label='To EMP ID')
    
    
    class Meta:
        model=Employees
        fields=['e_department','e_name',]
        
    def filter_by_emp_id_range(self,queryset,name,value):
        if name=='emp_id_min':
            return queryset.filter(employee_id__gte=value)
        elif name=='emp_id_max':
            return queryset.filter(employee_id__lte=value)
        return queryset