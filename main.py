
import sqlite3

from src.extraccion import extraer_datos
from src.transformacion import transformar_datos
from src.carga import cargar_datos

RUTA_CSV = "datos/ventas.csv"
RUTA_DB = "ventas_analiticas.db"


def ejecutar_pipeline():
    print("INICIO DEL PROCESO ETL")

    # 1. Extracción
    datos = extraer_datos(RUTA_CSV)

    if datos is None:
        print("El proceso se detuvo durante la extracción.")
        return

    # 2. Transformación
    datos_limpios = transformar_datos(datos)

    if datos_limpios is None:
        print("El proceso se detuvo durante la transformación.")
        return

    # 3. Carga
    insertados = cargar_datos(datos_limpios, RUTA_DB)

    # 4. Verificación de persistencia
    try:
        conexion = sqlite3.connect(RUTA_DB)

        total = conexion.execute(
            "SELECT COUNT(*) FROM ventas_limpias"
        ).fetchone()[0]

        conexion.close()

        print("Registros nuevos insertados:", insertados)
        print("Total de registros almacenados:", total)

    except sqlite3.Error as error:
        print("Error al verificar la persistencia:", error)

    print("PROCESO ETL FINALIZADO")


if __name__ == "__main__":
    ejecutar_pipeline()

    
