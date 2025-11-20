# cyber_security

# CRM Django - Sistema de Gestión de Clientes

Una aplicación Django para gestionar clientes, compañías e interacciones comerciales.

##  Características

- Gestión de clientes, compañías y representantes de ventas
- Registro de interacciones (llamadas, emails, reuniones, etc.)
- Vista CRM con filtros y ordenamiento
- 500,000+ interacciones de datos ficticios
- Interfaz web responsive

##  Requisitos Previos

- Python 3.8+
- pip (gestor de paquetes de Python)
- Git

##  Instalación y Ejecución

### 1. Clonar el repositorio
```bash
git clone https://github.com/landerpsaavedrah/cyber_security.git
cd crm_project
```
### 2. Crear y activar entorno virtual
```bash
# Crear environment
python -m venv env
# Activar environment (Windows)
env\Scripts\activate
# Activar environment (Linux/Mac)
source env/bin/activate
```

### 3. Instalar dependencias
```bash
pip install django faker
```

### 4. Configurar la base de datos
```bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate
```

### 5. Poblar la base de datos con datos ficticios
```bash
python create_fake_data.py
```

## Nota: Este script creará:

- 3 usuarios representantes

- 20 compañías

- 1,000 clientes

- 50,000 interacciones (cambiar a 500,000 modificando el script)

### 6. Crear superusuario (opcional)
```bash
python manage.py createsuperuser
```
### 7. Poblar la base de datos con datos ficticios
```bash
python create_fake_data.py
```

### 8. Ejecutar el servidor
```bash
python manage.py runserver
```
### 9. Abrir la pagina
```bash
http://127.0.0.1:8080/crm/
```
