
import pandas as pd

def extraer_datos(ruta):
    try:
        datos = pd.read_csv(ruta)
        print("Extracción realizada correctamente.")
        print("Registros extraídos:", len(datos))
        return datos

    except FileNotFoundError:
        print("Error: no se encontró el archivo:", ruta)
        return None

    except pd.errors.EmptyDataError:
        print("Error: el archivo CSV está vacío.")
        return None

    except Exception as error:
        print("Error durante la extracción:", error)
        return None
