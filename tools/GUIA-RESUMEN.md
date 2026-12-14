# Guía del resumen diario

El resumen vive en un bloque JSON dentro de la página. `tools/actualizar.sh` lo descifra, lo reemplaza y lo vuelve a cifrar con la misma contraseña y salt.

## Enfoque (importante)
Procables **compra en pesos**. Sus proveedores de cable (construcción, potencia, aluminio, cobre desnudo) cambian su lista en pesos **sin fórmula y en fechas irregulares**; algunos respetan el precio del pedido y otros cobran al precio del día de la factura. Por eso el resumen NO explica el día a día del cobre: dice **hacia dónde empuja la presión sobre las listas de precios en pesos** y por qué.

- La medida central es el **cobre en pesos** = cobre COMEX (USD/lb) × 2.20462 × USD/MXN, en MXN/kg.
- La presión se juzga por cómo se movió el cobre en pesos en **1 semana y 1 mes**: si sube de forma sostenida, los proveedores tienden a subir su lista (con retraso); si baja, tardan en bajarla y hay margen para negociar.
- Separar las dos causas: cuánto viene del cobre en dólares y cuánto del peso. Un peso más fuerte puede compensar una subida del cobre, y al revés.

## Historial
`tools/historial.csv` guarda un renglón por día publicado: `fecha,hora,cobre_usd_lb,usdmxn,cobre_mxn_kg` (cobre_mxn_kg con 2 decimales, calculado con código). La página dibuja con este archivo la gráfica "Cobre en pesos". Cada corrida agrega (o reemplaza, si ya existe) el renglón de hoy y hace commit de este archivo junto con index.html. Para las comparaciones de 1 semana y 1 mes usa el renglón más cercano a esa fecha (igual o anterior); si el historial no llega tan atrás, busca en la web el cobre y el tipo de cambio de esa fecha y calcula. Si no se puede confirmar, pon "s/d" en ese dato.

## Formato (todos los campos son obligatorios)

```json
{
 "fecha": "15 dic 2026",          // fecha corta en español
 "iso": "2026-12-15",
 "hora": "06:31",                  // hora CDMX de la actualización (24 h; la página la muestra como 6:31 a.m.)
 "cobre": 5.40,                    // COMEX, USD/lb (referencia de la calculadora)
 "usdmxn": 19.83,                  // tipo de cambio MXN por USD
 "tono": "baja",                   // presión sobre las listas en pesos: alza | baja | lateral | rebote (cambió de dirección)
 "tono_txt": "Presión de baja",    // 2-3 palabras, ej. "Presión de alza", "Presión de baja", "Sin presión clara", "Cambio de dirección"
 "titular": "…",                   // 1 oración, máx 170: hacia dónde empuja la presión sobre las listas en pesos, por qué y qué conviene hacer al comprar
 "datos": [                        // exactamente 4, en este orden; c = "u" (sube), "d" (baja) o ""
  {"k":"Cobre en pesos","v":"$236/kg","c":"d"},
  {"k":"vs 1 semana","v":"−2.00 %","c":"d"},
  {"k":"vs 1 mes","v":"−5.20 %","c":"d"},
  {"k":"USD/MXN","v":"19.83","c":""}
 ],
 "paso": [                         // 2-4 puntos: qué movió al cobre en dólares y al peso en las últimas 24-48 h
  {"t":"La Fed subió su tasa 25 pb y apunta a más alzas en 2027.","u":"https://…artículo exacto…"}
 ],
 "vigilar": [                      // 2-4 puntos: próximos eventos con fecha, solo futuros
  {"t":"Mar 15 dic: precios al productor (PPI) de EE.UU.","u":"https://www.bls.gov/schedule/…"}
 ],
 "fuentes": [{"t":"Trading Economics","u":"https://…"}]
}
```

## Links en "paso" y "vigilar"
- Cada punto lleva su link `u`: en "paso", el artículo o nota exacta de donde salió el dato (la página que abriste, no la portada del sitio ni una búsqueda); en "vigilar", el calendario oficial o el anuncio del evento (BLS, Fed, INEGI, Banxico, NBS de China) o una nota que lo confirme.
- Solo links https que abriste ese día. Si un punto no tiene un link confiable, cambia el punto por otro que sí lo tenga.
- El texto `t` mide máx 110 caracteres y no repite el link.
- Ya no existe la sección "Para Procables": lo práctico para compras (adelantar, pedir lo justo, negociar la lista) va en una sola idea dentro del titular cuando aplique.

## Reglas de redacción
- Porcentajes con 2 decimales, un espacio antes de % y signo explícito: +1.20 %, −2.00 %. Fechas en el texto como "Mar 15 dic".
- Español de México, frases cortas y directas, sin adjetivos de relleno.
- Solo hechos de fuentes consultadas ese día; nunca inventar cifras. Si un dato no se pudo confirmar, no se incluye.
- Los eventos de "vigilar" deben ser futuros respecto a la fecha del resumen.
