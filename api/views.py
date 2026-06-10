from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from students.models import Student
from employees.models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework import mixins
from rest_framework.generics import ListAPIView, RetrieveAPIView,ListCreateAPIView,CreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import viewsets
from blogs.models import *
from blogs.serializers import *
from .pagination import CustomPagination
from employees.filters import EmployeeFilter
from rest_framework.filters import SearchFilter,OrderingFilter

# Create your views here.


#function based views
@api_view(['GET','POST','PUT','DELETE'])
def StudentsView(request,id=None):
    if request.method=="GET":
        if id:
            try:
                students=Student.objects.get(id=id)
                serializer=StudentsSerializer(students,)
                return Response({"status":status.HTTP_200_OK,
                            "data":serializer.data})
            except:
                return Response({"status":status.HTTP_400_BAD_REQUEST})
        students=Student.objects.all()
        serializer=StudentsSerializer(students,many=True)
        return Response({"status":status.HTTP_200_OK,
                            "data":serializer.data})
    
    elif request.method=="PUT":
        
        if id:
            try:
                students=Student.objects.get(id=id)
                serializer=StudentsSerializer(students, data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return Response(serializer.data, status=status.HTTP_200_OK)
            except:
                return Response(status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_400_BAD_REQUEST) 
        
    elif request.method=="POST":
        serializer=StudentsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method=="DELETE":
        if not id:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        try:
            student=Student.objects.get(id=id)
            student.delete()
            return Response(status=status.HTTP_200_OK)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        
        
#class based views
"""class Employee(APIView):
    def get(self,request):
        employees=Employees.objects.all()
        serializer=EmployeeSerializer(employees,many=True)
        return Response({"status":status.HTTP_200_OK,"value":serializer.data})
    def post(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status":status.HTTP_201_CREATED,"values":serializer.data})
        
        return Response({"status":status.HTTP_400_BAD_REQUEST})
    
        
class EmployeeDetails(APIView):
    def get_object(self,id):
        try:
            return Employee.objects.get(id=id)
        except Employees.DoesNotExist:
            raise Http404
        
    def get(self,request, id):
        try:
            employees=Employees.objects.get(id=id)
            serializer=EmployeeSerializer(employees)
            return Response({
                "status":status.HTTP_200_OK,
                "data":serializer.data
            })
        except Employees.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        
    def put(self,request,id):
        employee=Employees.objects.get(id=id)
        serializer=EmployeeSerializer(employee, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                "status":status.HTTP_200_OK,
                "data":serializer.data
            })
        return Response(
            serializer.errors
        )
            
    def delete(self,request,id):
        try:
            employee=Employees.objects.get(id=id)
            employee.delete()
            
            return Response({
                "message":"Deleted successfully",
                "status":status.HTTP_204_NO_CONTENT
            })
        except Employees.DoesNotExist:
            return Response({"error":"Employee with given id not found"})
        
    def patch(self,request,id):
        try:
            employee=Employees.objects.get(id=id)
            serializer=EmployeeSerializer(employee,data=request.data,partial=True)
            
            if serializer.is_valid():
                serializer.save()
                return Response({
                "status": status.HTTP_200_OK,
                "data": serializer.data
            })

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        except Employees.DoesNotExist:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        """

#Using Mixins and genrics
"""
class Employee(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Employees.objects.all()
    serializer_class=EmployeeSerializer
    
    def get(self,request):
        return self.list(request)
    
    def post(self,request):
        return self.create(request)
    
class EmployeeDetails(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset=Employees.objects.all()
    serializer_class=EmployeeSerializer
    lookup_field="id"
    
    def get(self,request,id):
        return self.retrieve(request,id)
    
    def put(self,request,id):
        return self.update(request,id)
    
    def delete(self,request,id):
        return self.destroy(request,id)

        """
    
#Using generics
"""
class Employee(ListAPIView,CreateAPIView):
    queryset=Employees.objects.all()
    serializer_class=EmployeeSerializer
    

class EmployeeDetails(RetrieveUpdateDestroyAPIView):
    queryset=Employees.objects.all()
    serializer_class=EmployeeSerializer
    lookup_field="id"
    """
    
#Viewsets
""" 
class EmployeeDetails(viewsets.ViewSet):
    def list(self,request):
        queryset=Employees.objects.all()
        serializer=EmployeeSerializer(queryset,many=True)
        return Response(serializer.data)
    
    def create(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status":status.HTTP_201_CREATED,"payload":serializer.data})
        return Response(serializer.errors)
    
    def retrieve(self,request,pk=None):
        employee_=get_object_or_404(Employees,pk=pk)
        serializer=EmployeeSerializer(employee_)
        return Response(serializer.data,status=status.HTTP_400_BAD_REQUEST)
    
    def update(self,request,pk=None):
        employee=get_object_or_404(Employees,pk=pk)
        serializer=EmployeeSerializer(employee,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    def delete(self,request,pk=None):
        employee=get_object_or_404(Employees,pk=pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
        
        """
        
#Using ModelViewsets
class EmployeeDetails(viewsets.ModelViewSet):
    queryset=Employees.objects.all()
    serializer_class=EmployeeSerializer
    pagination_class=CustomPagination
    filterset_class=EmployeeFilter
class BlogsView(ListCreateAPIView):
    queryset=Blogs.objects.all()
    serializer_class=BlogsSerializer
    filter_backends=[SearchFilter,OrderingFilter]
    search_fields=['blog_title']
    ordering_fields=['id']
class CommentsView(ListCreateAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    
class BlogDetailView(RetrieveUpdateDestroyAPIView):
    queryset=Blogs.objects.all()
    serializer_class=BlogsSerializer
    lookup_field="pk"
    
    

class CommentDetailView(RetrieveUpdateDestroyAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    lookup_field="pk"