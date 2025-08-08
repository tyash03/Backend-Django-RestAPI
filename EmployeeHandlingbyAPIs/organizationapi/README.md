# Employee Management API

A Django REST Framework-based API for managing employees and departments.

## Project Structure

```
organizationapi/
├── organizationapi/
│   ├── company1/
│   │   ├── models.py          # Database models
│   │   ├── views.py           # API views
│   │   ├── serializers.py     # Data serializers
│   │   ├── urls.py            # URL routing
│   │   └── admin.py           # Admin interface
│   ├── settings.py            # Django settings
│   └── urls.py                # Main URL configuration
├── requirements.txt            # Python dependencies
└── manage.py                  # Django management script
```

## Features

- **Employee Management**: Create, read, update, and delete employees
- **Department Management**: Manage company departments
- **RESTful API**: Full CRUD operations via REST endpoints
- **Admin Interface**: Django admin for easy data management
- **Filtering & Search**: Advanced filtering and search capabilities
- **Pagination**: Automatic pagination for large datasets

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Create superuser (optional):
```bash
python manage.py createsuperuser
```

4. Run the development server:
```bash
python manage.py runserver
```

## API Endpoints

### Base URL: `http://127.0.0.1:8000/`

### API Root
- **GET** `/api/root/` - API documentation and available endpoints

### Departments
- **GET** `/api/departments/` - List all departments
- **POST** `/api/departments/` - Create a new department
- **GET** `/api/departments/{id}/` - Get specific department
- **PUT** `/api/departments/{id}/` - Update department
- **DELETE** `/api/departments/{id}/` - Delete department

### Employees
- **GET** `/api/employees/` - List all employees
- **POST** `/api/employees/` - Create a new employee
- **GET** `/api/employees/{id}/` - Get specific employee
- **PUT** `/api/employees/{id}/` - Update employee
- **DELETE** `/api/employees/{id}/` - Delete employee

### Query Parameters for Employees
- `search`: Search by first_name, last_name, or email
- `department`: Filter by department ID
- `gender`: Filter by gender (M/F/O)
- `is_active`: Filter by active status
- `ordering`: Sort by fields (e.g., `first_name`, `salary`, `hire_date`)

## Data Models

### Department
- `name` (CharField): Department name
- `description` (TextField): Optional description
- `created_at` (DateTimeField): Creation timestamp
- `updated_at` (DateTimeField): Last update timestamp

### Employee
- `first_name` (CharField): Employee's first name
- `last_name` (CharField): Employee's last name
- `email` (EmailField): Unique email address
- `phone` (CharField): Phone number (optional)
- `date_of_birth` (DateField): Birth date (optional)
- `gender` (CharField): Gender choice (M/F/O)
- `department` (ForeignKey): Associated department
- `salary` (DecimalField): Salary amount (optional)
- `hire_date` (DateField): Employment start date
- `is_active` (BooleanField): Employment status
- `created_at` (DateTimeField): Record creation timestamp
- `updated_at` (DateTimeField): Last update timestamp

## Admin Interface

Access the Django admin at `http://127.0.0.1:8000/admin/` to manage:
- Departments
- Employees

## Example API Usage

### Create a Department
```bash
curl -X POST http://127.0.0.1:8000/api/departments/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Engineering", "description": "Software development team"}'
```

### Create an Employee
```bash
curl -X POST http://127.0.0.1:8000/api/employees/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john.doe@company.com",
    "phone": "+1234567890",
    "gender": "M",
    "department": 1,
    "salary": "75000.00"
  }'
```

### Search Employees
```bash
curl "http://127.0.0.1:8000/api/employees/?search=john&department=1&is_active=true"
```

## Issues Fixed

1. ✅ **Missing App Registration**: Added `company1` to `INSTALLED_APPS`
2. ✅ **Empty Models**: Created comprehensive `Department` and `Employee` models
3. ✅ **Missing API Views**: Implemented REST API views with ViewSets
4. ✅ **Missing Serializers**: Created proper serializers for data validation
5. ✅ **Empty URL Configuration**: Set up proper URL routing
6. ✅ **Missing Dependencies**: Added Django REST Framework and django-filter
7. ✅ **Database Migrations**: Created and applied migrations
8. ✅ **Admin Interface**: Registered models in Django admin

## Next Steps

1. Add authentication and permissions
2. Implement data validation and business logic
3. Add unit tests
4. Configure for production deployment
5. Add API documentation with Swagger/OpenAPI 