
# Persistencia e Integración de Scripts ETL

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un proceso ETL utilizando Python, Pandas y SQLite para automatizar la extracción, transformación y persistencia de datos de ventas.

El objetivo es limpiar un conjunto de datos transaccionales y almacenarlo en una base de datos local para su posterior análisis.

## 2. Estructura del proyecto

```text
Persistencia_ETL/
│
├── datos/
│   └── ventas.csv
│
├── src/
│   ├── extraccion.py
│   ├── transformacion.py
│   └── carga.py
│
├── sql/
│   └── esquema.sql
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 3. Requisitos

- Python 3.10 o superior.
- Pandas.
- SQLite3 (incluido en Python).
- Git para clonar el repositorio.

## 4. Pasos para ejecutar

1. Clonar el repositorio:

   `git clone URL_DEL_REPOSITORIO`

2. Ingresar a la carpeta del proyecto:

   `cd Persistencia_ETL`

3. Instalar las dependencias:

   `pip install -r requirements.txt`

4. Ejecutar el proceso ETL:

   `python main.py`

La base de datos SQLite se crea automáticamente durante la carga.

## 5. Descripción del proceso ETL

### Extracción

El módulo `extraccion.py` utiliza Pandas para leer el archivo CSV y contempla errores de archivo inexistente, archivo vacío y otros errores de lectura.

### Transformación

El módulo `transformacion.py` realiza las siguientes operaciones:

- Eliminación de registros duplicados mediante `id_venta`.
- Eliminación de filas sin producto o cantidad.
- Reemplazo de ciudades faltantes por "Sin especificar".
- Conversión de cantidad a tipo entero.
- Recalculación del importe total.

### Carga y persistencia

El módulo `carga.py` almacena los registros limpios en una base de datos SQLite llamada `ventas_analiticas.db`.

La tabla destino se denomina `ventas_limpias`.

El esquema de la tabla está documentado en `sql/esquema.sql`.

## 6. Diseño del patrón de datos

El dataset contiene información de ventas con los siguientes campos:

- `id_venta`: identificador único de la venta.
- `fecha`: fecha de la operación.
- `id_cliente`: identificador del cliente.
- `producto`: producto vendido.
- `cantidad`: unidades vendidas.
- `ciudad`: ubicación de la venta.
- `estado`: estado de la operación.
- `categoria`: categoría del producto.
- `precio_unitario`: precio por unidad.
- `importe_total`: importe total de la venta.

La clave primaria de la tabla destino es `id_venta`.

## 7. Prevención de duplicados

Se utiliza `INSERT OR IGNORE` junto con la clave primaria `id_venta`.

Esta estrategia permite ejecutar el proceso varias veces sin insertar nuevamente registros que ya existen.

## 8. Manejo de errores

El proyecto contempla:

- Errores durante la lectura del CSV.
- Archivo inexistente o vacío.
- Errores de SQLite durante la persistencia.
- Reversión de la transacción ante errores de carga.
- Cierre de conexiones mediante `finally`.

## 9. Resultados de las pruebas

Se realizaron pruebas de ejecución desde cero y de repetición del proceso.

| Indicador | Resultado |
|---|---:|
| Registros extraídos | 503 |
| Registros después de la limpieza | 498 |
| Registros insertados inicialmente | 498 |
| Nuevos registros en la segunda ejecución | 0 |

Las pruebas verificaron la persistencia de los datos y la prevención de duplicados.

## 10. Reproducibilidad

El proceso completo se ejecuta desde `main.py`, que coordina los módulos de extracción, transformación y carga.

La ejecución repetida mantiene la integridad de los datos mediante la clave primaria y `INSERT OR IGNORE`.


## 11. Prueba de ejecución repetida

Para comprobar que el proceso es reproducible, se ejecuta el archivo principal más de una vez:

```bash
python main.py
```

En la primera ejecución se insertan 498 registros en la base de datos SQLite.

En la segunda ejecución se detectan los registros existentes y no se insertan duplicados.

Resultados comprobados:

- Primera ejecución: 498 registros insertados.
- Segunda ejecución: 0 registros nuevos.
- Total almacenado: 498 registros.

Esta prueba confirma que la estrategia de persistencia evita duplicaciones mediante la clave primaria `id_venta` y la instrucción `INSERT OR IGNORE`.

