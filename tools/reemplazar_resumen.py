#!/usr/bin/env python3
"""Reemplaza el bloque de resumen del Tablero del Cobre con un JSON nuevo.
Uso: python3 reemplazar_resumen.py pagina.html resumen.json
Valida el JSON antes de escribir; si algo falla, no toca la página."""
import json, re, sys
from datetime import date

REQ = {"fecha": str, "iso": str, "hora": str, "cobre": (int, float), "usdmxn": (int, float),
       "tono": str, "tono_txt": str, "titular": str, "datos": list, "paso": list,
       "vigilar": list, "fuentes": list}
TONOS = {"alza", "baja", "rebote", "lateral"}

def validar(d):
    for k, t in REQ.items():
        if k not in d: raise ValueError(f"falta '{k}'")
        if not isinstance(d[k], t): raise ValueError(f"'{k}' tiene tipo incorrecto")
    date.fromisoformat(d["iso"])
    if d["tono"] not in TONOS: raise ValueError(f"tono debe ser uno de {sorted(TONOS)}")
    if not (1 <= d["cobre"] <= 20): raise ValueError("cobre fuera de rango (USD/lb)")
    if not (10 <= d["usdmxn"] <= 40): raise ValueError("usdmxn fuera de rango")
    if len(d["titular"]) > 170: raise ValueError("titular demasiado largo (máx 170)")
    if len(d["datos"]) != 4: raise ValueError("datos debe tener 4 elementos")
    for x in d["datos"]:
        if set(x) - {"k", "v", "c"} or x.get("c", "") not in ("", "u", "d"): raise ValueError(f"dato inválido: {x}")
    d.pop("procables", None)  # sección retirada del tablero (dic 2026)
    for k in ("paso", "vigilar"):
        if not (2 <= len(d[k]) <= 4): raise ValueError(f"'{k}' debe tener 2 a 4 puntos")
        for l in d[k]:
            if not isinstance(l, dict) or set(l) != {"t", "u"}: raise ValueError(f"cada punto de '{k}' debe ser {{\"t\": texto, \"u\": link}}: {l}")
            if not isinstance(l["t"], str) or not l["t"].strip() or len(l["t"]) > 110: raise ValueError(f"texto vacío o demasiado largo en '{k}' (máx 110): {l['t']}")
            if not isinstance(l["u"], str) or not l["u"].startswith("https://") or len(l["u"]) > 400 or any(c in l["u"] for c in ' "<>'): raise ValueError(f"link inválido en '{k}' (https:// sin espacios): {l['u']}")
    for f in d["fuentes"]:
        if not str(f.get("u", "")).startswith("https://"): raise ValueError("fuente sin https")

def main(pagina, nuevo):
    html = open(pagina, encoding="utf8").read()
    d = json.load(open(nuevo, encoding="utf8"))
    validar(d)
    js = json.dumps(d, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    bloque = ('        <!--RESUMEN-INICIO-->\n        <script type="application/json" id="resumen">\n'
              + js + '\n        </script>\n        <!--RESUMEN-FIN-->')
    patron = re.compile(r"        <!--RESUMEN-INICIO-->.*?        <!--RESUMEN-FIN-->", re.S)
    if len(patron.findall(html)) != 1: raise SystemExit("No encontré exactamente un bloque RESUMEN en la página")
    html2 = patron.sub(lambda m: bloque, html)
    json.loads(re.search(r'<script type="application/json" id="resumen">\n(.*?)\n        </script>', html2, re.S).group(1))
    open(pagina, "w", encoding="utf8").write(html2)
    print("Resumen reemplazado:", d["fecha"], d["hora"])

if __name__ == "__main__":
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
