# Control de gastos

Aplicación web para registrar y revisar mis gastos. Python valida los datos de un archivo CSV y genera un JSON de ejemplo; una página HTML con JavaScript permite capturar gastos nuevos, los guarda en el navegador, muestra totales por categoría y por mes, y exporta todo a Excel.

## Funciones

- Formulario para agregar gastos (fecha, monto, categoría, descripción) y botón para eliminarlos.
- Guardado local con `localStorage`: los gastos se conservan al cerrar y volver a abrir la página.
- Filtro por mes, tarjetas de totales y gráficas de barras por categoría y por mes.
- Exportación a Excel (`.xlsx`) con dos hojas: **Gastos** (todos los registros) y **Resumen** (total por mes y total general).

> Los datos viven en el navegador y el dispositivo donde se capturaron. Si borras los datos de navegación, se pierden; exporta a Excel como respaldo.

## ¿Por qué hice este proyecto?

<!-- Completa con tu motivación real: qué problema resuelve y qué reto técnico te interesó. -->

Quería una forma sencilla de ver en qué se va mi dinero sin depender de una app externa. El reto técnico estaba en separar responsabilidades: Python se encarga de validar y resumir los datos, y el navegador solo los presenta, así que la página puede publicarse como sitio estático en GitHub Pages.

## Cómo ejecutarlo

**En línea:** abre la página publicada en GitHub Pages; no necesitas instalar nada.

**Localmente:** Python 3.9 o superior, sin librerías externas. La exportación a Excel usa [SheetJS](https://sheetjs.com/) desde un CDN, así que necesita conexión a internet.

```bash
# 1. Clona el repositorio y entra a la carpeta
git clone https://github.com/TU-USUARIO/control-gastos.git
cd control-gastos

# 2. Valida gastos.csv y genera datos.json
python procesar_gastos.py

# 3. Ejecuta las pruebas
python -m unittest test_procesar_gastos.py

# 4. Abre la página en un servidor local
python -m http.server 8000
```

Luego abre <http://localhost:8000> en tu navegador. Abrir `index.html` directamente con doble clic no funciona, porque el navegador bloquea la lectura de `datos.json` desde un archivo local.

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
| `test_procesar_gastos.py` | Pruebas de validación y resumen |
| `gastos.csv` | Datos de ejemplo (octubre y noviembre de 2026) |
| `datos.json` | Salida del script; la página lo usa como datos iniciales |
| `index.html` | Formulario, guardado local, totales, gráficas, tabla y exportación a Excel |

## Bitácora con IA

<!-- Reemplaza cada bloque con una decisión real de tu proceso. No inventes ni copies ejemplos. -->

**Decisión 1: Separar validación y presentación.**
- *Le pedí a la IA:* <!-- por ejemplo: "una estructura para un control de gastos en Python y HTML" -->
- *Qué ajusté o descarté:* <!-- qué propuesta de la IA no usaste o cambiaste -->
- *Por qué:* <!-- razón técnica -->

**Decisión 2: Validación de datos.**
- *Le pedí a la IA:* <!-- -->
- *Qué ajusté o descarté:* <!-- -->
- *Por qué:* <!-- -->

**Decisión 3: Diseño de la interfaz.**
- *Le pedí a la IA:* <!-- -->
- *Qué ajusté o descarté:* <!-- -->
- *Por qué:* <!-- -->

**Decisión 4: Captura de gastos, guardado local y exportación a Excel.**
- *Le pedí a la IA:* <!-- -->
- *Qué ajusté o descarté:* <!-- -->
- *Por qué:* <!-- -->
