# Tablas eléctricas en JSON — ampacidad y caída de tensión

Datos abiertos de las tablas que se usan en obra para dimensionar conductores: **ampacidad IEC/NEC**, factores de corrección y **límites de caída de tensión por norma de país**.

Los mantiene [calculadoraselectricas.com](https://calculadoraselectricas.com), que también publica las calculadoras que los usan.

## Qué hay acá

| Archivo | Contenido |
|---|---|
| `data/ampacidad.json` | Ampacidad IEC (métodos B1 y C) y NEC 310.16 (60/75/90 °C), factores de temperatura y agrupamiento, límites de caída por país y tamaños comerciales de breaker |

## Formato

Cada fila de ampacidad es un par `[sección en mm², corriente en amperios]`:

```json
"ampacidad_iec_a": {
  "B1": [[1.5, 15.5], [2.5, 21], [4, 28], [6, 36], [10, 50]],
  "C":  [[1.5, 17.5], [2.5, 24], [4, 32], [6, 41], [10, 57]]
}
```

La tabla NEC trae las tres columnas de temperatura:

```json
"ampacidad_nec_a": [
  { "mm2": 4, "calibre": "12 AWG", "c60": 20, "c75": 25, "c90": 30 }
]
```

## Condiciones (leer antes de usar)

- **IEC 60364-5-52 / NBR 5410** — cobre, aislamiento PVC 70 °C, **2 conductores cargados**, 30 °C de ambiente.
- **NEC 2023, Tabla 310.16** — cobre, hasta 3 conductores en cañería, 30 °C de ambiente.
- Los valores de tabla **no incluyen correcciones**. Se aplican multiplicando:

```js
ampacidad_real = ampacidad_tabla * factor_temperatura * factor_agrupamiento;
// 10 mm² en cañería, 40 °C, 2 circuitos: 50 * 0.87 * 0.80 = 34.8 A
```

## Uso rápido

```bash
curl -s https://calculadoraselectricas.com/api/v1/ampacidad.json | jq '.ampacidad_iec_a.B1'
```

Con Python:

```python
import json, urllib.request

datos = json.load(urllib.request.urlopen("https://calculadoraselectricas.com/api/v1/ampacidad.json"))
tabla = dict((mm2, a) for mm2, a in datos["ampacidad_iec_a"]["B1"])
print(tabla[10])          # 50 A
```

## Caída de tensión máxima por país

| País | Norma | Límite |
|---|---|---|
| Chile | NCh Elec 4/2003 · RIC | 3 % |
| Colombia | RETIE · NTC 2050 | 3 % acometida / 5 % total |
| Brasil | NBR 5410 | 4 % terminal / 7 % total |
| España | REBT ITC-BT-19 | 3 % alumbrado / 5 % usos |
| Argentina | AEA 90364 §771 | 5 % |
| Paraguay | Reglamento BT ANDE | 5 % |
| EE.UU. / México | NEC 210.19(A) | 3 % ramal + 5 % total (recomendación) |
| Resto | IEC 60364 | 4 % |

> Los valores de **AEA 90364** y del **Reglamento de Baja Tensión de la ANDE** corresponden al criterio habitualmente aplicado: sus PDF oficiales no están públicamente accesibles. Si tenés el pliego, mandalo y lo corregimos.

## Licencia

**CC BY 4.0.** Uso comercial permitido citando la fuente con enlace a [calculadoraselectricas.com](https://calculadoraselectricas.com).

Si encontrás un valor equivocado, abrí un issue: preferimos corregir la fuente antes que dejar el error circulando.
