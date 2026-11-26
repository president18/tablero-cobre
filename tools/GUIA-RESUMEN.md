# Guía del resumen diario

El resumen vive en un bloque JSON dentro de la página. `tools/actualizar.sh` lo descifra, lo reemplaza y lo vuelve a cifrar con la misma contraseña y salt.

## Formato (todos los campos son obligatorios)

```json
{
 "fecha": "26 nov 2026",          // fecha corta en español
 "iso": "2026-11-26",
 "hora": "06:31",                  // hora CDMX de la actualización
 "cobre": 5.38,                    // COMEX, USD/lb (referencia de la calculadora)
 "usdmxn": 19.72,                  // tipo de cambio MXN por USD
 "tono": "rebote",                 // alza | baja | rebote | lateral
 "tono_txt": "Rebote frágil",      // 2-3 palabras
 "titular": "…",                   // 1 oración, máx 170 caracteres: qué pasa con el cobre y por qué
 "datos": [                        // exactamente 4; c = "u" (verde), "d" (rojo) o ""
  {"k":"COMEX","v":"$5.38/lb","c":""},
  {"k":"Hoy","v":"+0.2%","c":"u"},
  {"k":"Último mes","v":"−19.4%","c":"d"},
  {"k":"Contra 1 año","v":"+2.4%","c":"u"}
 ],
 "paso": ["…"],                    // 2-4 puntos, máx 95 caracteres: qué movió al cobre en las últimas 24-48 h
 "procables": ["…"],               // 2-4 puntos, máx 95: qué significa para un distribuidor de cable en México
 "vigilar": ["…"],                 // 2-4 puntos, máx 95: próximos eventos con fecha (ej. "Vie 4 dic: empleo en EE.UU.")
 "fuentes": [{"t":"Trading Economics","u":"https://…"}]
}
```

## Reglas de redacción
- Español de México, frases cortas y directas, sin adjetivos de relleno.
- Solo hechos de fuentes consultadas ese día; nunca inventar cifras. Si un dato no se pudo confirmar, no se incluye.
- El primer punto de "procables" siempre da el costo aproximado por kilo: cobre × 2.20462 × tipo de cambio.
- No dar recomendaciones de inversión; sí implicaciones prácticas (comprar en partes, vigencia de cotizaciones, inventario).
- Los eventos de "vigilar" deben ser futuros respecto a la fecha del resumen.
