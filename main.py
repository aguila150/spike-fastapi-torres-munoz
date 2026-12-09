
from fastapi import FastAPI
import math

app = FastAPI()


paradas = [
    {
        "calle": "Avenida Escalada",
        "altura": 4550,
        "latitud": -34.6792,
        "longitud": -58.4680,
        "avenida_que_corta": "Escuela Tecnica de Villa Lugano"
    },
    {
        "calle": "Avenida Escalada",
        "altura": 4600,
        "latitud": -34.6798,
        "longitud": -58.4672,
        "avenida_que_corta": "Saenz Valiente"
    },
    {
        "calle": "Avenida Escalada",
        "altura": 4650,
        "latitud": -34.6805,
        "longitud": -58.4665,
        "avenida_que_corta": "Alberto Zorrilla"
    }
]



def calcular_distancia(lat1, lon1, lat2, lon2):

    radio_tierra = 6371000

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    diferencia_lat = lat2 - lat1
    diferencia_lon = lon2 - lon1

    a = (
        math.sin(diferencia_lat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(diferencia_lon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radio_tierra * c





@app.get("/api/ok")
def estado():
    return {"estado": "ok"}






@app.post("/api/localizacion")
def consultar_direccion(coordenadas: dict):

        latitud = coordenadas["latitud"]
        longitud = coordenadas["longitud"]

        if not paradas:
            raise HTTPException(
                status_code=404,
                detail="No hay paradas registradas"
            )

        parada_cercana = min(
            paradas,
            key=lambda parada: calcular_distancia(
                latitud,
                longitud,
                parada["latitud"],
                parada["longitud"]
            )
        )

        return parada_cercana
