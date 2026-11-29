# Control de gastos

Aplicación web para registrar y revisar mis gastos. Python valida los datos de un archivo CSV y genera un JSON de ejemplo; una página HTML con JavaScript permite capturar gastos nuevos, los guarda en el navegador, muestra totales por categoría y por mes, y exporta todo a Excel.

**Demo en vivo:** <https://angelchj.github.io/control-gastos/>

![Vista de la aplicación](captura.png)

## ¿Por qué hice este proyecto?

Quería una forma sencilla de ver en qué se va mi dinero sin depender de una app externa. El reto técnico estaba en separar responsabilidades: Python se encarga de validar y resumir los datos, y el navegador solo los presenta, así que la página puede publicarse como sitio estático en GitHub Pages.

## Funciones

- Formulario para agregar gastos (fecha, monto, categoría y descripción) y botón para eliminarlos.
- Guardado local con `localStorage`: los gastos se conservan al cerrar y volver a abrir la página.
- Filtro por mes, tarjetas de totales y gráficas de barras por categoría y por mes.
- Exportación a Excel (`.xlsx`) con dos hojas: **Gastos** (todos los registros) y **Resumen** (total por mes y total general).

> Los datos se guardan en el navegador y el dispositivo donde se capturaron. Si borras los datos de navegación, se pierden; exporta a Excel como respaldo.

## Cómo ejecutarlo

**En línea:** abre la demo en GitHub Pages; no necesitas instalar nada.

**Localmente:** Python 3.9 o superior, sin librerías externas. La exportación a Excel usa [SheetJS](https://sheetjs.com/) desde un CDN, así que necesita conexión a internet.

```bash
# 1. Clona el repositorio y entra a la carpeta
git clone https://github.com/angelchj/control-gastos.git
cd control-gastos

# 2. Valida gastos.csv y genera datos.json
python procesar_gastos.py

# 3. Ejecuta las pruebas
python -m unittest test_procesar_gastos.py

# 4. Abre la página en un servidor local
python -m http.server 8000
```

Luego abre <http://localhost:8000> en tu navegador. Abrir `index.html` con doble clic no carga los datos de ejemplo, porque el navegador bloquea la lectura de `datos.json` desde un archivo local.

La primera vez que abres la página se cargan los gastos de ejemplo de `datos.json`. Después, todo lo que captures o elimines se guarda en el navegador.

Para cambiar los datos de ejemplo, edita `gastos.csv` con este formato y vuelve a ejecutar el paso 2:

```csv
fecha,monto,categoria,descripcion
2026-11-14,85.00,comida,Café y pan
```

- `fecha`: formato `AAAA-MM-DD`.
- `monto`: número mayor que cero.
- `categoria`: `comida`, `transporte`, `hogar`, `salud`, `ocio` u `otros`.

Si una fila no cumple estas reglas, el script la omite y muestra un aviso con el número de línea.

## Estructura

| Archivo | Función |
|---|---|
| `procesar_gastos.py` | Lee `gastos.csv`, valida cada fila y genera `datos.json` |
| `test_procesar_gastos.py` | Pruebas de validación y resumen (6 casos) |
| `gastos.csv` | Datos de ejemplo (octubre y noviembre de 2026) |
| `datos.json` | Salida del script; la página lo usa como datos iniciales |
| `index.html` | Formulario, guardado local, totales, gráficas, tabla y exportación a Excel |
| `captura.png` | Vista de la aplicación para este README |

## Bitácora con IA

Desarrollé el proyecto con ayuda de Claude (IA de Anthropic). Estas son las decisiones principales del proceso.

### Decisión 1: Sitio estático en lugar de un servidor con Flask

- **Qué le pedí a la IA:** una página web en HTML con Python para llevar el control de mis gastos.
- **Qué propuso:** dos caminos. El primero era un servidor con Flask y SQLite, con más código en Python pero que solo funciona en mi computadora. El segundo era usar Python para procesar los datos y HTML con JavaScript para la interfaz, de modo que la página pudiera publicarse en GitHub Pages.
- **Qué decidí:** elegí el sitio estático y descarté Flask.
- **Por qué:** GitHub Pages no ejecuta Python, solo sirve archivos estáticos. Con Flask, quien revisara mi portafolio tendría que descargar e instalar el proyecto para verlo; con la versión estática puede probarlo en vivo desde un enlace. A cambio, Python dejó de ser el servidor y su papel pasó a ser validar los datos y generar `datos.json`.

### Decisión 2: Pasar de editar un CSV a capturar gastos en la página

- **Qué le pedí a la IA:** la primera versión solo mostraba los gastos de `gastos.csv`, y para agregar uno había que editar el archivo y volver a ejecutar el script. Le pedí que el usuario pudiera ingresar sus gastos en la página, que se guardaran de manera local y que pudieran exportarse a Excel.
- **Qué propuso:** un formulario en la página, guardado con `localStorage` del navegador y exportación a `.xlsx` con la librería SheetJS.
- **Qué decidí:** cambié el alcance del proyecto, porque una herramienta de gastos que obliga a editar un CSV a mano no es práctica para el uso diario. Conservé el script de Python como fuente de los datos de ejemplo y de las reglas de validación.
- **Por qué:** así la aplicación se puede usar desde el navegador, incluso en el celular, sin instalar nada y sin perder la parte de Python.

### Decisión 3: Aceptar los límites del guardado local

- **Qué le pregunté a la IA:** cómo se guardarían los datos sin un servidor y qué riesgos tenía hacerlo así.
- **Qué me explicó:** con `localStorage`, los datos se guardan en el navegador y el dispositivo donde se capturaron. No se sincronizan entre dispositivos y se pierden si se borran los datos de navegación. Además, la exportación necesita internet porque SheetJS se descarga de un CDN.
- **Qué decidí:** mantuve el guardado local en vez de agregar una base de datos en línea, y agregué en la página un aviso para exportar a Excel como respaldo. También usé las mismas reglas de validación en JavaScript que en Python (fecha válida, monto mayor que cero y categoría permitida), para que un gasto capturado en la página cumpla las mismas condiciones que uno del CSV.
- **Por qué:** una base de datos en línea requiere un servidor, lo que contradice la decisión 1. El Excel cumple la función de respaldo y además permite analizar los gastos fuera de la página.

### Decisión 4: Verificación y publicación por etapas

- **Qué le pedí a la IA:** saber si al subir los archivos la página ya funcionaría en GitHub Pages, y los comandos para subirla desde la terminal del IDE.
- **Qué me indicó:** subir el contenido de la carpeta y no la carpeta completa, porque `index.html` debe estar en la raíz del repositorio. También me explicó que la demo quedaría en `https://angelchj.github.io/control-gastos/` y que mi página personal va en un repositorio aparte.
- **Qué decidí:** subir el proyecto en varios commits (script, pruebas, página y documentación) en lugar de uno solo, para que el historial muestre cómo evolucionó. Antes de publicar, la IA probó la página en un navegador automático (agregar, recargar, filtrar, eliminar y exportar) y encontró que en celular las fechas de la tabla se partían en dos líneas, así que se corrigió.
- **Por qué:** un historial por etapas permite revisar cada cambio por separado, y probar antes de publicar evita subir errores que solo aparecen en ciertas pantallas.
