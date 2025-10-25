# Proyecto de Automatización QA - Swag Labs

## Propósito del Proyecto

El presente proyecto tiene como objetivo automatizar pruebas de la página web **Swag Labs** (https://www.saucedemo.com/). Utilizando el framework Pytest y la librería Selenium para verificar la funcionalidad, desde el flujo de inicio de sesión, pasando por la visualización del inventario y terminando con la revisión del carrito de compras.

Se usaron fixtures de Pytest para la gestión del driver y el estado de la sesión.

## Tecnologías Utilizadas

|        Tecnología      |                               Descripción                               |
| ---------------------- | ----------------------------------------------------------------------- |
| **Python**             | Lenguaje principal.                                                     |
| **Pytest**             | Framework de pruebas para escribir y ejecutar los casos de prueba.      |
| **Selenium WebDriver** | Herramienta de interacción directa con el navegador.                    |
| **webdriver-manager**  | Librería usada para la gestión automática de los drivers del navegador. |
| **Firefox**            | Navegador utilizado para la ejecución de las pruebas.                   |


## Instalación de Dependencias

Para poder ejecutar las pruebas, se requiere tener Python instalado y posteriormente instalar las librerías necesarias: Selenium, Pytest y webdriver-manager.

## Cómo Ejecutar las Pruebas

Las pruebas se podrán ejecutar utilizando el comando pytest.

Importante: Ejecutar el comando desde el directorio raíz del proyecto (donde se encuentran las carpetas tests y utils).

1. Ejecutar Todas las Pruebas

Se puede descubrir y ejecutar todos los archivos de prueba ubicados en la carpeta *tests*:
"pytest tests"

2. Ejecutar Pruebas y Generar Reporte HTML

Se podrá visualizar y generar un reporte HTML detallado usando el plugin pytest-html para visualizar los resultados. El reporte se encuentra disponible en la carpeta 'reports/'