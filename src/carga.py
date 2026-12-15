
import sqlite3

def cargar_datos(datos, ruta_db):
    if datos is None:
        print("No hay datos para cargar.")
        return 0

    conexion = None

    try:
        conexion = sqlite3.connect(ruta_db)

        conexion.execute("""
            CREATE TABLE IF NOT EXISTS ventas_limpias (
                id_venta INTEGER PRIMARY KEY,
                fecha TEXT,
                id_cliente INTEGER,
                producto TEXT,
                cantidad INTEGER,
                ciudad TEXT,
                estado TEXT,
                categoria TEXT,
                precio_unitario REAL,
                importe_total REAL
            )
        """)

        columnas = ", ".join(datos.columns)
        marcadores = ", ".join(["?"] * len(datos.columns))

        consulta = f"""
            INSERT OR IGNORE INTO ventas_limpias ({columnas})
            VALUES ({marcadores})
        """

        cambios_antes = conexion.total_changes

        conexion.executemany(
            consulta,
            datos.itertuples(index=False, name=None)
        )

        conexion.commit()

        insertados = conexion.total_changes - cambios_antes

        print("Carga realizada correctamente.")
        print("Registros nuevos insertados:", insertados)

        return insertados

    except sqlite3.Error as error:
        if conexion:
            conexion.rollback()

        print("Error durante la carga:", error)
        return 0

    finally:
        if conexion:
            conexion.close()
