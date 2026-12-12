"""Ejemplo: leer la tabla de ampacidad y calcular una sección."""
import json, urllib.request

URL = "https://calculadoraselectricas.com/api/v1/ampacidad.json"

def cargar():
    with urllib.request.urlopen(URL, timeout=15) as r:
        return json.load(r)

def ampacidad(mm2, metodo="B1", temp=30, circuitos=1, datos=None):
    """Corriente admisible de un cable según IEC 60364-5-52."""
    datos = datos or cargar()
    tabla = dict((s, a) for s, a in datos["ampacidad_iec_a"][metodo])
    base = tabla.get(mm2)
    if base is None:
        raise ValueError(f"sección {mm2} mm² no tabulada")
    ft = datos["factor_temperatura"][str(temp)]
    fg = datos["factor_agrupamiento"][str(circuitos)]
    return base * ft * fg

if __name__ == "__main__":
    d = cargar()
    print("4 mm² en cañería:", ampacidad(4, datos=d), "A")
    print("10 mm² a 40 °C, 2 circuitos:", round(ampacidad(10, temp=40, circuitos=2, datos=d), 1), "A")
