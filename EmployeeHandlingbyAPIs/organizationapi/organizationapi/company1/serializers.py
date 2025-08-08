from rest_framework import serializers
from .models import Organization, Company, Employee

class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = '__all__'

class CompanySerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(source='organization.name', read_only=True)
    class Meta:
        model = Company
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class EmployeeSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.name', read_only=True)
    organization_name = serializers.CharField(source='company.organization.name', read_only=True)
    class Meta:
        model = Employee
        fields = '__all__'
        read_only_fields = ['hire_date', 'created_at', 'updated_at'] 