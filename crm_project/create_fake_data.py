import os
import sys
import django
from datetime import datetime, timedelta
import random

# Agregar la ruta del proyecto al path
project_path = r'C:\Users\ACER\Documents\empresas\Prueba Cyber Security\crm_project'
sys.path.append(project_path)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crm_project.settings')

django.setup()

# Ahora importa después de configurar Django
from django.contrib.auth.models import User
from faker import Faker
from crm.models import Company, Customer, Interaction

fake = Faker()

def create_fake_data():
    print("Creando datos ficticios...")
    
    # Crear 3 usuarios representantes
    users = []
    for i in range(3):
        user = User.objects.create_user(
            username=fake.user_name(),
            email=fake.email(),
            password='password123'
        )
        users.append(user)
        print(f"Usuario creado: {user.username}")
    
    # Crear 20 compañías
    companies = []
    for _ in range(20):
        company = Company.objects.create(name=fake.company())
        companies.append(company)
        print(f"Compañía creada: {company.name}")
    
    # Crear 1000 clientes
    customers = []
    for i in range(1000):
        customer = Customer.objects.create(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            birth_date=fake.date_of_birth(minimum_age=18, maximum_age=65),
            company=random.choice(companies),
            sales_rep=random.choice(users)
        )
        customers.append(customer)
        if i % 100 == 0:
            print(f"Clientes creados: {i}/1000")
    
    print("Creando interacciones...")
    # Crear 500 interacciones por cliente
    interaction_types = ['Call', 'Email', 'SMS', 'Facebook', 'Meeting']
    
    for i, customer in enumerate(customers):
        for j in range(50):  # Reducido para prueba
            days_ago = random.randint(0, 365)
            interaction_date = datetime.now() - timedelta(days=days_ago)
            
            Interaction.objects.create(
                customer=customer,
                interaction_type=random.choice(interaction_types),
                interaction_date=interaction_date,
                notes=fake.sentence()
            )
        
        if i % 50 == 0:
            print(f"Procesando cliente {i}/1000")
    
    print("¡Datos creados exitosamente!")

if __name__ == '__main__':
    create_fake_data()