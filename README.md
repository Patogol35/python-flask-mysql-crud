Sistema de Gestión de Productos

API REST desarrollada con Python y Flask, integrada con una base de datos MySQL, que permite gestionar productos mediante operaciones CRUD (Create, Read, Update, Delete).
El proyecto implementa endpoints para registrar, consultar, actualizar y eliminar productos, utilizando solicitudes HTTP y respuestas en formato JSON.

---

🚀 Tecnologías utilizadas:

Backend

- Python

- Flask

- Flask-CORS

- MySQL Connector/Python

- API REST

Base de datos

- MySQL

Herramientas de desarrollo

- Visual Studio Code

- MySQL Workbench

- Postman

- GitHub

---

✨ Funcionalidades

- Listar productos

- Crear productos

- Editar productos

- Eliminar productos

- Actualizar listado


---

⚙️ Instalación y Configuración 

1. Crear la base de datos


Abrir MySQL Workbench y ejecutar las siguientes instrucciones SQL:

```bash

CREATE DATABASE jorge_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE jorge_db;


```

La tabla productos se crea automáticamente al ejecutar el backend si todavía no existe.

2. Clonar el repositorio

```bash

git clone https://github.com/Patogol35/python-flask-mysql-crud


 ```

3. Entrar a la carpeta del backend:

```bash

cd python-flask-mysql-crud

```

4. Crear un entorno virtual:

```bash

python -m venv venv

```

5. Activar el entorno virtual en Windows:

```bash

venv\Scripts\activate

```

6. Instalar las dependencias:

```bash

pip install -r requirements.txt

```

7. Instalar MySQL Connector/Python

Con el entorno virtual activado, ejecutar:

```bash

pip install mysql-connector-python

```

Este paquete permite establecer la conexión entre Python y la base de datos MySQL.

9. Ejecutar el proyecto

```bash

python app.py

```

El servidor estará disponible en:

http://127.0.0.1:5000


---

📌 Endpoints principales

La API REST permite realizar operaciones CRUD completas sobre los productos.

- GET / Verificar el funcionamiento de la API

- GET /productos Obtener todos los productos

- GET /productos/{id} Obtener un producto específico por ID

- POST /productos Crear un nuevo producto

- PUT /productos/{id} Actualizar un producto existente

- DELETE /productos/{id} Eliminar un producto

Ejemplos de uso

Obtener todos los productos

- GET /productos

Obtener un producto por ID

- GET /productos/1

Crear un producto

- POST /productos

Ejemplo del cuerpo de la petición:

{
  "nombre": "Laptop Dell",
  "descripcion": "Laptop para trabajo y desarrollo",
  "precio": 850,
  "categoria": "Tecnología"
}

Actualizar un producto

- PUT /productos/1

Ejemplo del cuerpo de la petición:

{
  "nombre": "Laptop HP",
  "descripcion": "Laptop actualizada para trabajo y desarrollo",
  "precio": 950,
  "categoria": "Tecnología"
}

Eliminar un producto

- DELETE /productos/1


---

Objetivo del proyecto

Este proyecto fue desarrollado con el propósito de implementar y demostrar el funcionamiento de una API REST utilizando Python y Flask, integrando una base de datos relacional MySQL.
Permite aplicar conocimientos de programación backend, conexión y gestión de bases de datos, desarrollo de servicios web y pruebas de endpoints mediante Postman.

---

👨‍💻 Autor

Jorge Patricio Santamaría

Máster en Ingeniería de Software y Sistemas Informáticos

---

