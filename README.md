# CyberLogAnalyzer

CyberLogAnalyzer es una aplicacion en Python para analizar archivos `.log`, detectar posibles ataques de fuerza bruta y visualizar resultados en un dashboard web.

El proyecto incluye una version CLI, persistencia en SQLite y una interfaz Flask con Bootstrap y Chart.js para consultar metricas de seguridad de forma simple.

## Objetivo de ciberseguridad

El objetivo es identificar patrones basicos de ataque en logs de autenticacion. En esta version, el sistema detecta posibles ataques de fuerza bruta cuando una misma IP acumula 5 o mas eventos `LOGIN_FAILED`.

Ejemplo de linea analizada:

```text
2026-06-16 10:15:32 LOGIN_FAILED user=admin ip=192.168.1.50
```

Este proyecto esta pensado para practicar conceptos de:

- Analisis de logs
- Deteccion basada en reglas
- Persistencia de eventos de seguridad
- Visualizacion de alertas
- Desarrollo de herramientas defensivas simples

## Tecnologias usadas

- Python 3
- Flask
- SQLite
- Bootstrap
- Chart.js
- HTML/Jinja2

## Estructura del proyecto

```text
CyberLogAnalyzer/
+-- app.py
+-- database.py
+-- detector.py
+-- main.py
+-- parser.py
+-- requirements.txt
+-- templates/
|   +-- dashboard.html
+-- logs/
|   +-- sample.log
+-- .gitignore
+-- README.md
```

## Instalacion

1. Clona o descarga el proyecto.

2. Entra a la carpeta del proyecto:

```bash
cd CyberLogAnalyzer
```

3. Crea un entorno virtual, recomendado:

```bash
python -m venv venv
```

4. Activa el entorno virtual en Windows:

```bash
venv\Scripts\activate
```

5. Instala dependencias:

```bash
python -m pip install -r requirements.txt
```

Si `python` apunta al alias de Microsoft Store en Windows, usa la ruta real de tu instalacion de Python o revisa la configuracion de aliases en Windows.

## Uso CLI

La version CLI lee todos los archivos `.log` dentro de la carpeta `logs`, parsea los eventos, guarda la informacion en SQLite y muestra alertas en consola.

Ejecuta:

```bash
python main.py
```

Para reiniciar la base de datos:

```bash
python main.py reset-db
```

Salida esperada con `logs/sample.log`:

```text
=== CyberLogAnalyzer ===
Eventos parseados: 8
Eventos guardados en SQLite: 8
Alertas guardadas en SQLite: 1
Archivos con lineas invalidas: 1

Posibles ataques de fuerza bruta detectados:
  - IP 192.168.1.50 tuvo 5 LOGIN_FAILED contra usuario(s): admin, root
```

## Uso dashboard web

Primero ejecuta la CLI para cargar datos en SQLite:

```bash
python main.py
```

Luego inicia Flask:

```bash
python app.py
```

Abre el navegador en:

```text
http://127.0.0.1:5000
```

El dashboard muestra:

- Total de eventos procesados
- Total de alertas generadas
- Top IPs con mas `LOGIN_FAILED`
- Tabla de alertas de fuerza bruta
- Grafica de intentos fallidos por IP
- Grafica de eventos por tipo
- Grafica de alertas por IP

Nota: Bootstrap y Chart.js se cargan por CDN, por lo que se necesita conexion a internet para ver los estilos y graficas correctamente.

## Ejemplos de alertas

Una alerta se genera cuando una IP tiene 5 o mas eventos `LOGIN_FAILED`.

Ejemplo:

```text
IP: 192.168.1.50
Intentos fallidos: 5
Usuarios afectados: admin, root
Tipo: Posible fuerza bruta
```

Eventos de entrada que disparan la alerta:

```text
2026-06-16 10:15:32 LOGIN_FAILED user=admin ip=192.168.1.50
2026-06-16 10:15:44 LOGIN_FAILED user=admin ip=192.168.1.50
2026-06-16 10:16:01 LOGIN_FAILED user=admin ip=192.168.1.50
2026-06-16 10:16:13 LOGIN_FAILED user=root ip=192.168.1.50
2026-06-16 10:16:29 LOGIN_FAILED user=admin ip=192.168.1.50
```

## Capturas pendientes

Agrega capturas cuando tengas el dashboard abierto en el navegador.

Sugerencias:

- Vista general del dashboard
- Grafica de intentos fallidos por IP
- Tabla de alertas
- Ejecucion de la CLI en PowerShell

Ejemplo de espacio reservado:

```text
docs/screenshots/dashboard.png
docs/screenshots/cli-output.png
```

## Ideas futuras

- Filtros por fecha, IP o tipo de evento
- Carga de archivos `.log` desde el dashboard
- Exportacion de alertas a CSV
- Severidad de alertas: baja, media, alta
- Deteccion de multiples tipos de ataque
- Busqueda de eventos por usuario
- Tests automatizados con `pytest`
- Dockerfile para ejecutar el proyecto en contenedor
- Autenticacion para proteger el dashboard
- Soporte para formatos de log adicionales

## Archivos principales

- `parser.py`: parsea lineas de logs y crea objetos `LogEntry`.
- `detector.py`: detecta posibles ataques de fuerza bruta.
- `database.py`: crea tablas SQLite y guarda eventos/alertas.
- `main.py`: ejecuta el flujo CLI.
- `app.py`: inicia el dashboard Flask.
- `templates/dashboard.html`: interfaz web con Bootstrap y Chart.js.
- `logs/sample.log`: archivo de ejemplo para probar el analizador.
