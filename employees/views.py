from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Avg, Q
from django.contrib import messages
from .models import Employee

# Create your views here.
def employee_list(request):
    query = request.GET.get('q')
    if query:
        employees = Employee.objects.filter(
            Q(name__icontains=query) | 
            Q(email__icontains=query) | 
            Q(department__icontains=query)
        )
    else:
        employees = Employee.objects.all()
    return render(request, 'employees/employee_list.html', {'employees': employees})

def employee_create(request):
    if request.method == 'POST':
        try:
            name = request.POST['name']
            email = request.POST['email']
            department = request.POST['department']
            
            # Validation
            try:
                salary = int(request.POST['salary'])
                if salary < 0 or salary > 1000000:
                    raise ValueError("Salary must be between 0 and 1,000,000.")
            except ValueError as e:
                messages.error(request, f"Invalid Salary: {e}")
                return render(request, 'employees/employee_form.html', {'employee': request.POST})

            Employee.objects.create(
                name=name,
                email=email,
                department=department,
                salary=salary,
            )
            messages.success(request, "Employee created successfully!")
            return redirect('employee_list')
        except Exception as e:
            messages.error(request, f"Error creating employee: {e}")
            return render(request, 'employees/employee_form.html', {'employee': request.POST})
            
    return render(request, 'employees/employee_form.html')

def employee_update(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        try:
            employee.name = request.POST['name']
            employee.email = request.POST['email']
            employee.department = request.POST['department']
            
            # Validation
            try:
                salary = int(request.POST['salary'])
                if salary < 0 or salary > 1000000:
                    raise ValueError("Salary must be between 0 and 1,000,000.")
                employee.salary = salary
            except ValueError as e:
                messages.error(request, f"Invalid Salary: {e}")
                return render(request, 'employees/employee_form.html', {'employee': employee})

            employee.save()
            messages.success(request, "Employee updated successfully!")
            return redirect('employee_list')
        except Exception as e:
            messages.error(request, f"Error updating employee: {e}")
            return render(request, 'employees/employee_form.html', {'employee': employee})

    return render(request, 'employees/employee_form.html', {'employee': employee})

def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        try:
            employee.delete()
            messages.success(request, "Employee deleted successfully!")
            return redirect('employee_list')
        except Exception as e:
            messages.error(request, f"Error deleting employee: {e}")
    return render(request, 'employees/employee_confirm_delete.html', {'employee': employee})

def dashboard_view(request):
    total_employees = Employee.objects.count()
    avg_salary = Employee.objects.aggregate(Avg('salary'))['salary__avg'] or 0
    avg_salary = int(avg_salary) # Round to integer for display
    dept_stats = Employee.objects.values('department').annotate(count=Count('id'))
    department_count = len(dept_stats)
    recent_employees = Employee.objects.order_by('-id')[:5]

    context = {
        'total_employees': total_employees,
        'avg_salary': avg_salary,
        'dept_stats': list(dept_stats),
        'department_count': department_count,
        'recent_employees': recent_employees
    }
    return render(request, 'employees/dashboard.html', context)

