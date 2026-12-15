
def transformar_datos(datos):
    if datos is None:
        print("No hay datos para transformar.")
        return None

    datos_limpios = datos.copy()

    # Eliminar registros duplicados
    datos_limpios = datos_limpios.drop_duplicates(
        subset=["id_venta"]
    )

    # Eliminar filas sin producto o cantidad
    datos_limpios = datos_limpios.dropna(
        subset=["producto", "cantidad"]
    )

    # Completar ciudades faltantes
    datos_limpios["ciudad"] = datos_limpios["ciudad"].fillna(
        "Sin especificar"
    )

    # Convertir cantidad a entero
    datos_limpios["cantidad"] = datos_limpios["cantidad"].astype(int)

    # Recalcular importe total
    datos_limpios["importe_total"] = (
        datos_limpios["cantidad"] *
        datos_limpios["precio_unitario"]
    )

    print("Transformación realizada correctamente.")
    print("Registros finales:", len(datos_limpios))

    return datos_limpios
