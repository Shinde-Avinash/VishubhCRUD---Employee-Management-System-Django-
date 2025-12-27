import random
from django.core.management.base import BaseCommand
from employees.models import Employee

class Command(BaseCommand):
    help = 'Populate the database with dummy employee data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Generating dummy data...')
        
        # Check for Faker
        try:
            from faker import Faker
            fake = Faker()
            has_faker = True
        except ImportError:
            has_faker = False
            self.stdout.write(self.style.WARNING('Faker not found. Using simple random data.'))

        departments = ['Engineering', 'HR', 'Sales', 'Marketing', 'Finance', 'Design']
        
        employees_to_create = []
        for i in range(50):
            if has_faker:
                name = fake.name()
                email = fake.email()
            else:
                first_names = ['John', 'Jane', 'Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank']
                last_names = ['Doe', 'Smith', 'Johnson', 'Brown', 'Williams', 'Jones', 'Miller', 'Davis']
                name = f"{random.choice(first_names)} {random.choice(last_names)}"
                email = f"{name.lower().replace(' ', '.')}@example.com"
            
            department = random.choice(departments)
            salary = random.randint(40000, 150000)
            
            employees_to_create.append(Employee(
                name=name,
                email=email,
                department=department,
                salary=salary
            ))

        Employee.objects.bulk_create(employees_to_create)
        self.stdout.write(self.style.SUCCESS(f'Successfully created {len(employees_to_create)} dummy employees.'))
