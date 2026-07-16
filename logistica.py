import database

def obtener_articulos_criticos():

    df = database.simular_inventario()

    criticos = df[df["Cantidad"] < df["Umbral_Minimo"]]

    return criticos


def generar_reporte():

    criticos = obtener_articulos_criticos()

    if criticos.empty:

        return "Todos los suministros están operativos."

    mensaje = "🚨 ALERTA LOGÍSTICA\n\n"

    for _, fila in criticos.iterrows():

        mensaje += (
            f"Artículo: {fila['Articulo']}\n"
            f"Stock: {fila['Cantidad']}\n"
            f"Mínimo: {fila['Umbral_Minimo']}\n\n"
        )

    return mensaje