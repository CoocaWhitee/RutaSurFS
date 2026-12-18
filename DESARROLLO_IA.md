Registro de uso de IA

Usé Claude (Anthropic) principalmente para dos cosas: ir verificando que el código que hacía
estuviera correcto y buscar ayuda en contenidos que no eran de mi conocimiento, como
el dígito verificador del RUT y los ViewSets.

Lo que más me costó y donde tuve que pedir ayuda:

La validación del RUT. Al principio no funcionaba: un RUT con espacios se guardaba igual y no
entendía por qué. El problema era que el método validate_rut quedó fuera de la clase
ClienteSerializer por la sangría, entonces Django REST Framework nunca lo ejecutaba. Además no
sabía cómo calcular el dígito verificador (módulo 11) ni por qué un RUT escrito con puntos
pasaba como si no estuviera repetido; tuve que revisar el RUT ya normalizado y usar self.instance
para que al editar un cliente no lo tomara como duplicado de sí mismo.

La validación de la patente. No sabía cómo revisar las tres condiciones (mínimo 6 caracteres,
solo letras y números, y mayúsculas) y me ayudó a armarla paso a paso.

La validación del costo total. La escribí con value = 0 en vez de value <= 0, lo que daba error
de sintaxis, y además el mensaje decía lo contrario de la regla.

Mostrar el nombre del propietario y de la categoría en los GET. No sabía cómo agregarlos sin
cambiar el modelo, y se hizo con to_representation.

La conexión con MySQL. Se me instaló Django 6.1, que no funciona con MySQL 8.0, así que instalé
Django 6.0. Después hice migrate sin guardar settings.py y las tablas se crearon en SQLite, y
también escribí import pymysql sin haber instalado la librería.

Las pruebas en Postman. La primera vez todas las peticiones POST daban error 500 porque las URL
de la colección quedaron sin la barra final, y hubo que corregir el archivo de la colección.

La entrega. El requirements.txt generado desde PowerShell quedó en otra codificación (UTF-16) y
hubo que dejarlo en UTF-8, y mi versión de MySQL Workbench no tenía el menú Server, así que el
archivo .sql lo exporté con mysqldump.
