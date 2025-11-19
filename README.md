# API Stand Tests – User Creation (firstName Parameter)

Este proyecto contiene una suite de pruebas automatizadas en **Python + Pytest** diseñadas para validar el comportamiento del endpoint de creación de usuarios, con enfoque en el parámetro **firstName**.

El objetivo es verificar cómo responde la API frente a valores válidos, límites, datos inválidos y escenarios negativos.

---

## 🧪 Tecnologías utilizadas
- Python 3
- Pytest
- Requests (cliente HTTP)
- JSON Schema (validaciones básicas)

---

## 📂 Estructura del proyecto

api_stand_tests/
│── configuration.py # Configuración base (URL, rutas)
│── sender_stand_request.py # Métodos para realizar las peticiones
│── data.py # Datos de prueba centralizados
│── create_user_test.py # Suite principal de pruebas
│── conftest.py # Fixtures reutilizables

yaml
Copiar código

---

## 🚦 ¿Qué validan las pruebas?

### ✔ Casos positivos
- Crear usuario con `firstName` válido.
- Crear usuario con longitud mínima aceptada.
- Crear usuario con longitud máxima permitida.

### ❌ Casos negativos
- `firstName` vacío.
- `firstName` demasiado corto o demasiado largo.
- `firstName` con números.
- `firstName` con caracteres especiales.
- `firstName` de tipo no permitido (int, boolean, null, etc.).

Cada caso valida:

- Código de estado HTTP.
- Mensaje de error esperado.
- Integridad del JSON de respuesta.

---

## ▶️ Cómo ejecutar las pruebas

### 1. Instalar dependencias
```bash
pip install pytest requests
2. Ejecutar la suite
bash
Copiar código
pytest

## 📌 Propósito del proyecto
Este proyecto forma parte de mi portafolio de QA Automation, demostrando:

Uso práctico de Pytest

Diseño de casos de prueba orientados a API REST

Validaciones negativas y de borde

Buenas prácticas al estructurar pruebas y datos

## 📄 Autor
Andrés Fajardo
QA Engineer
