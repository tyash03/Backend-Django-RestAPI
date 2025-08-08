from django.contrib import admin
from .models import Organization, Company, Employee

# Register your models here.

@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'organization', 'description', 'created_at']
    search_fields = ['name']
    list_filter = ['organization', 'created_at']

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'company', 'salary', 'hire_date', 'is_active']
    list_filter = ['company', 'gender', 'is_active', 'hire_date']
    search_fields = ['first_name', 'last_name', 'email']
    list_editable = ['is_active']
