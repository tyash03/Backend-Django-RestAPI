from django.http import HttpResponse
from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Organization, Company, Employee
from .serializers import OrganizationSerializer, CompanySerializer, EmployeeSerializer

def home_page(request):
    print("Home Page")
    return HttpResponse("Welcome to the Employee Management API")

class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    filterset_fields = ['organization']
    search_fields = ['name']
    ordering_fields = ['name', 'created_at']

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    filterset_fields = ['company', 'gender', 'is_active']
    search_fields = ['first_name', 'last_name', 'email']
    ordering_fields = ['first_name', 'last_name', 'hire_date', 'salary']

@api_view(['GET'])
def api_root(request):
    return Response({
        'organizations': '/api/organizations/',
        'companies': '/api/companies/',
        'employees': '/api/employees/',
        'admin': '/admin/',
    })
