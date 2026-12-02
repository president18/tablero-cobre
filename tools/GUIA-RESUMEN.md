# Guía del resumen diario

El resumen vive en un bloque JSON dentro de la página. `tools/actualizar.sh` lo descifra, lo reemplaza y lo vuelve a cifrar con la misma contraseña y salt.

## Enfoque (importante)
Procables **compra en pesos**. Sus proveedores de cable (construcción, potencia, aluminio, cobre desnudo) cambian su lista en pesos **sin fórmula y en fechas irregulares**; algunos respetan el precio del pedido y otros cobran al precio del día de la factura. Por eso el resumen NO explica el día a día del cobre: dice **hacia dónde empuja la presión sobre las listas de precios en pesos** y por qué.

- La medida central es el **cobre en pesos** = cobre COMEX (USD/lb) × 2.20462 × USD/MXN, en MXN/kg.
- La presión se juzga por cómo se movió el cobre en pesos en **1 semana y 1 mes**: si sube de forma sostenida, los proveedores tienden a subir su lista (con retraso); si baja, tardan en bajarla y hay margen para negociar.
- Separar las dos causas: cuánto viene del cobre en dólares y cuánto del peso. Un peso más fuerte puede compensar una subida del cobre, y al revés.

## Historial
`tools/historial.csv` guarda un renglón por día publicado: `fecha,hora,cobre_usd_lb,usdmxn,cobre_mxn_kg` (cobre_mxn_kg con 2 decimales, calculado con código). Cada corrida agrega (o reemplaza, si ya existe) el renglón de hoy y hace commit de este archivo junto con index.html. Para las comparaciones de 1 semana y 1 mes usa el renglón más cercano a esa fecha (igual o anterior); si el historial no llega tan atrás, busca en la web el cobre y el tipo de cambio de esa fecha y calcula. Si no se puede confirmar, pon "s/d" en ese dato.

## Formato (todos los campos son obligatorios)

```json
{
 "fecha": "3 dic 2026",           // fecha corta en español
 "iso": "2026-12-03",
 "hora": "06:31",                  // hora CDMX de la actualización
 "cobre": 5.56,                    // COMEX, USD/lb (referencia de la calculadora)
 "usdmxn": 19.60,                  // tipo de cambio MXN por USD
 "tono": "alza",                   // presión sobre las listas en pesos: alza | baja | lateral | rebote (cambió de dirección)
 "tono_txt": "Presión de alza",    // 2-3 palabras, ej. "Presión de alza", "Presión de baja", "Sin presión clara", "Cambio de dirección"
 "titular": "…",                   // 1 oración, máx 170: hacia dónde empuja la presión sobre las listas en pesos y por qué (cobre en USD y peso)
 "datos": [                        // exactamente 4, en este orden; c = "u" (sube), "d" (baja) o ""
  {"k":"Cobre en pesos","v":"$240/kg","c":""},
  {"k":"vs 1 semana","v":"+1.2%","c":"u"},
  {"k":"vs 1 mes","v":"−8.5%","c":"d"},
  {"k":"USD/MXN","v":"19.60","c":""}
 ],
 "paso": ["…"],                    // 2-4 puntos, máx 95: qué movió al cobre en dólares y al peso en las últimas 24-48 h
 "procables": ["…"],               // 2-4 puntos, máx 95: qué significa para las compras en pesos (ver reglas)
 "vigilar": ["…"],                 // 2-4 puntos, máx 95: próximos eventos con fecha (ej. "Vie 4 dic: empleo en EE.UU.")
 "fuentes": [{"t":"Trading Economics","u":"https://…"}]
}
```

## Reglas de "procables"
- Primer punto: cobre en pesos hoy y su cambio contra 1 semana, ej. "Cobre en pesos: ~$240/kg, +1.2% en la semana ($5.56/lb × 2.20462 × 19.60)."
- Después, implicaciones prácticas según la presión:
  - Presión de alza: con proveedores que respetan el precio del pedido, conviene adelantar compras antes de que suban la lista; con los que cobran al precio de factura, adelantar no protege.
  - Presión de baja: pedir lo justo y pedir a los proveedores que bajen su lista; las listas tardan en bajar.
  - Sin presión clara: comprar normal.
- Si el aluminio se movió fuerte (más de 3% en la semana), mencionarlo: también se compra cable de aluminio. El cobre desnudo sigue al cobre casi 1 a 1; en el cable de construcción el cobre pesa menos (forro y fabricación).
- No dar recomendaciones de inversión.

## Reglas de redacción
- Español de México, frases cortas y directas, sin adjetivos de relleno.
- Solo hechos de fuentes consultadas ese día; nunca inventar cifras. Si un dato no se pudo confirmar, no se incluye.
- Los eventos de "vigilar" deben ser futuros respecto a la fecha del resumen.
