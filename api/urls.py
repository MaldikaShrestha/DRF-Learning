from django.urls import path,include
from .views import *
from rest_framework import views
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('employees',EmployeeDetails,basename='employee')


urlpatterns = [
    path('students/', StudentsView),
    path('students/<int:id>/',StudentsView),
    path('',include(router.urls)),
    path('blogs/',BlogsView.as_view()),
    path('comments/',CommentsView.as_view()),
    path('blogs/<int:pk>/',BlogDetailView.as_view()),
    path('comments/<int:pk>/',CommentDetailView.as_view()),

    #For APIViews and generics

    #for viewsets router
    
    
]
"""
    path('employees/',Employee.as_view()),
    path('employees/<int:id>/',EmployeeDetails.as_view())
"""
