import pandas as pd

def simular_inventario():

    datos = {

        "Articulo":[
            "Combustible",
            "Raciones",
            "Munición 7.62mm",
            "Baterías HF"
        ],

        "Cantidad":[
            15,
            120,
            5000,
            2
        ],

        "Umbral_Minimo":[
            30,
            50,
            1000,
            3
        ]
    }

    return pd.DataFrame(datos)
    