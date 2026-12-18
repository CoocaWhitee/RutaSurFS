RutaSur Fleet & Service API

API para el taller RutaSur hecha con Django 6.0, Django REST Framework 3.18.3 y MySQL 8.0.
Permite administrar clientes, categorías de servicio, vehículos y órdenes de trabajo.
Las vistas son basadas en clases (ModelViewSet) y las rutas se crean con un DefaultRouter.


Instalación

1. Crear la base de datos en MySQL Workbench:
   CREATE DATABASE rutasurfs_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   (También se puede importar el respaldo rutasurfs_db.sql.)

2. Crear el entorno virtual e instalar las librerías, en la carpeta donde está manage.py:
   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt

3. Copiar el archivo .env.example, renombrar la copia como .env y completar SECRET_KEY
   y DB_PASSWORD con sus propios datos. El .env no se entrega porque tiene credenciales.

4. Crear las tablas, cargar los datos de prueba y levantar el servidor:
   py manage.py migrate
   py manage.py loaddata datos_prueba
   py manage.py runserver

La API queda en http://127.0.0.1:8000/api/


Librerías usadas

Django 6.0, djangorestframework 3.18.3, PyMySQL 1.2.4 (conexión con MySQL)
y python-dotenv 1.2.3 (para leer el archivo .env).


Endpoints

Todos aceptan GET y POST en la lista, y GET, PUT, PATCH y DELETE en el detalle (con el id al final).

/api/clientes/      y  /api/clientes/<id>/
/api/categorias/    y  /api/categorias/<id>/
/api/vehiculos/     y  /api/vehiculos/<id>/
/api/ordenes/       y  /api/ordenes/<id>/

Filtro de categorías: /api/categorias/?activa=true o /api/categorias/?activa=false

Códigos de respuesta: 200 cuando todo sale bien, 201 al crear, 400 cuando falla
una validación o cuando se intenta borrar algo protegido, y 404 cuando el id no existe.


Ejemplos de JSON para enviar (POST o PUT)

Cliente:
    {
        "rut": "10.234.567-3",
        "nombre": "Ignacio Parra Lagos",
        "correo": "ignacio.parra@correo.cl",
        "telefono": "+56964445566"
    }

Categoría (si no se envía "activa", queda activa):
    {
        "nombre": "Frenos",
        "descripcion": "Cambio de pastillas, discos y líquido de frenos."
    }

Vehículo (propietario es el id del cliente):
    {
        "patente": "BNMK90",
        "marca": "Toyota",
        "modelo": "Corolla",
        "anio": 2022,
        "propietario": 1
    }

Orden de trabajo (si no se envía "estado", queda INGRESADA):
    {
        "folio": "OT-2001",
        "vehiculo": 1,
        "categoria": 1,
        "diagnostico": "Revisión de frenos delanteros.",
        "costo_total": "45000",
        "estado": "INGRESADA"
    }

Ejemplo de PATCH (solo se envía lo que se quiere cambiar):
    {
        "estado": "EN_REPARACION"
    }

Al hacer GET de un vehículo, además del id del propietario aparece "propietario_nombre".
En una orden aparecen "vehiculo_patente" y "categoria_nombre".


Validaciones

El RUT no puede tener espacios, debe tener un formato válido y un dígito verificador correcto.
Se puede escribir con o sin puntos y guion, y se guarda siempre como 12345678-5.
El año del vehículo debe estar entre 1960 y 2027.
La patente debe estar en mayúsculas, tener solo letras y números y mínimo 6 caracteres.
El costo total debe ser mayor a 0.
No se pueden crear ni modificar órdenes con una categoría inactiva.
Una orden no puede quedar FINALIZADA si el diagnóstico tiene menos de 15 caracteres.

Además, no se puede borrar un vehículo ni una categoría que tenga órdenes (PROTECT),
y si se borra un cliente se borran sus vehículos (CASCADE).


Datos de prueba (taller/fixtures/datos_prueba.json)

3 clientes, 3 categorías (2 activas y 1 inactiva: Lavado de motor), 4 vehículos
y 6 órdenes, 2 en cada estado.


Pruebas en Postman

Importar postman/RutaSur_API.postman_collection.json y usar Run collection, con la base
recién cargada y el servidor corriendo. Son 59 pruebas: casos correctos, un error 400
por cada validación y casos 404.


Decisiones

En el enunciado "activa" es True por defecto, así que lo dejé así.
La patente pide mínimo 6 caracteres en el enunciado y 5 en la rúbrica; dejé 6 para cumplir ambas.
El enunciado dice RUT con guion y el video sin guion, así que acepto las dos formas.
No usé JWT porque el profesor lo sacó de esta evaluación.
