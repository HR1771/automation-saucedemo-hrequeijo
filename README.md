# Automatización QA - SauceDemo

Framework de automatización de pruebas desarrollado en Python para el curso de Talento Tech (Trabajo Final Integrador).

## Propósito del proyecto

Automatizar pruebas funcionales de:

- **UI**: sitio demo [SauceDemo](https://www.saucedemo.com/) (login, inventario y carrito de compras), usando Selenium WebDriver y el patrón Page Object Model.
- **API**: API pública [ReqRes](https://reqres.in/) (métodos GET, POST y DELETE), usando la biblioteca Requests.

El framework genera reportes HTML (con capturas de pantalla de las pruebas de UI fallidas) y archivos de log para facilitar la depuración.

## Tecnologías utilizadas

- Python 3
- Pytest (framework de testing)
- Selenium WebDriver (pruebas de UI)
- Requests (pruebas de API)
- pytest-html (reportes HTML)
- pytest-check (validaciones no bloqueantes en API)
- pytest-rerunfailures (reintentos en pruebas de login)
- Behave (escenarios BDD de login, complementario)
- Git y GitHub (control de versiones)
- GitHub Actions (integración continua)

## Estructura del proyecto

```
automation-saucedemo/
├── .github/workflows/tests.yml   # Pipeline de GitHub Actions
├── data/
│   ├── users.csv                 # Datos de prueba para el login (parametrización)
│   └── products.json             # Datos de prueba de productos (carrito)
├── features/                     # Escenarios BDD con Behave (login)
│   ├── login.feature
│   ├── environment.py
│   └── steps/login_steps.py
├── pages/                        # Page Object Model
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── test_login.py             # UI: login válido e inválido (parametrizado con CSV)
│   ├── test_inventory.py         # UI: verificación del inventario
│   ├── test_cart.py              # UI: agregar producto al carrito (datos desde JSON)
│   └── test_api.py               # API: GET, POST, DELETE y caso de error (404)
├── utils/
│   ├── reader.py                 # Lectura de datos de prueba (CSV y JSON)
│   └── logger.py                 # Configuración del logging
├── conftest.py                   # Fixtures (driver, base_url, headers) y screenshots al fallar
├── pytest.ini                    # Configuración de pytest y del reporte HTML
├── requirements.txt              # Dependencias del proyecto
└── README.md
```

Al ejecutar las pruebas se crean automáticamente las carpetas `reports/` (reporte HTML y capturas) y `logs/` (archivos de log).

## Instalación

Requisitos previos: Python 3 y Google Chrome instalado (Selenium descarga el driver automáticamente).

1. Clonar el repositorio y ubicarse en la carpeta del proyecto.

2. (Opcional, recomendado) Crear y activar un entorno virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate      # Linux / macOS
   ```

3. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Ejecutar las pruebas

Ejecutar todas las pruebas (UI y API):

```bash
pytest
```

Otras opciones útiles:

```bash
pytest tests/test_api.py            # solo pruebas de API
pytest tests/test_login.py          # solo pruebas de login
pytest -k cart                      # pruebas cuyo nombre contenga "cart"
```

Escenarios BDD con Behave (opcional, abre el navegador de forma visible):

```bash
behave
```

## Casos de prueba

**UI (Selenium)**

| Archivo | Caso | Tipo |
|---|---|---|
| `test_login.py` | Login con usuario válido (`standard_user`) | Positivo |
| `test_login.py` | Login con credenciales inválidas (`admin`, `jose`) | Negativo |
| `test_inventory.py` | Productos, menú y filtro visibles en el inventario | Positivo |
| `test_cart.py` | Agregar un producto al carrito y verificar nombre y precio | Positivo |

Los datos del login se leen de `data/users.csv` (columnas `usuario`, `password`, `tipo_usuario`; `True` = login válido, `False` = login inválido). Para agregar un caso basta con sumar una fila al archivo. Los productos del carrito se leen de `data/products.json`.

**API (Requests)**

| Caso | Método | Validación |
|---|---|---|
| `test_obtener_usuario` | GET `/users/2` | Código 200, headers, estructura y contenido del JSON, tiempo de respuesta |
| `test_crear_usuario` | POST `/users/` | Código 201, estructura y contenido del JSON |
| `test_eliminar_usuario` | DELETE `/users/2` | Código 204 y cuerpo vacío |
| `test_usuario_no_encontrado` | GET `/users/23` | Código 404 (escenario de error) |

Las pruebas son independientes entre sí: cada prueba de UI abre su propio navegador (modo headless e incógnito) y la falla de una no afecta a las demás.

## Reportes y logs: cómo interpretarlos

**Reporte HTML** (`reports/report.html`): se genera automáticamente al ejecutar `pytest`. Abrirlo con cualquier navegador.

- En la parte superior se muestra el resumen: cantidad de pruebas ejecutadas y cuántas pasaron (*Passed*), fallaron (*Failed*), fueron reintentadas (*Rerun*), etc. Se puede filtrar por estado con las casillas.
- En la tabla, cada fila indica el resultado (*Result*), el nombre de la prueba (*Test*) y su duración (*Duration*).
- Al hacer clic en una fila se despliega el detalle. En las pruebas de UI fallidas se incluye la **captura de pantalla** del momento del error y el traceback con la línea que falló.
- El reporte es autocontenido (un único archivo HTML), por lo que se puede compartir fácilmente.

**Capturas de pantalla** (`reports/screenshots/`): se guardan automáticamente cuando falla una prueba de UI. El nombre incluye fecha, hora y nombre de la prueba, por ejemplo `20261120_134659_test_login_data1.png`.

**Logs** (`logs/log_DDMMAAAA_HHMMSS.log`): se crea un archivo por ejecución con los pasos clave de cada prueba. Si una prueba falla, se registra el error con su traceback, lo que ayuda a ubicar la causa.

## Integración continua

El workflow `.github/workflows/tests.yml` ejecuta las pruebas en GitHub Actions con cada `push` a `main`. El reporte HTML y los logs se guardan como **artefactos** de la ejecución (también cuando alguna prueba falla), y se pueden descargar desde la pestaña *Actions* del repositorio.

