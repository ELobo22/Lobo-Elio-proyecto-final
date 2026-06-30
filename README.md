Proyecto Final - Automatización QA

Propósito
Este proyecto tiene como objetivo demostrar habilidades en automatización de pruebas para APIs utilizando **Python**, **Pytest** y **Requests**. Se implementa el patrón **Page Object Model** adaptado a APIs, se generan reportes HTML con evidencias de fallos, y se utiliza **logging** para depuración. Está diseñado como proyecto final del curso de Automatización QA.

Tecnologías utilizadas
 Python 3.8+
 Pytest (framework de testing)
 Requests (cliente HTTP)
 pytest-html (generación de reportes HTML)
 Logging estándar de Python

Estructura del proyecto
 pages: Contiene las clases que representan los endpoints de la API (Page Object Model).
 tests: Casos de prueba organizados por recurso (posts, comments, flujos).
 utils: Utilidades como logger y captura de evidencias.
 conftest.py: Configuración de fixtures y hooks para pytest.
 pytest.ini: Configuración de pytest (marcadores, opciones por defecto).
 requirements.txt: Dependencias del proyecto.
 README.md: Esta documentación.

Instalación de dependencias
 pip install -r requirements.txt