"""Examen, prueba 10 (seguir instrucciones al pie de la letra). Uso: python3 comprobar.py respuesta.txt
La respuesta debe ser SOLO un JSON (sin texto alrededor ni ```), con:
  - "ciudades": lista de exactamente 5 capitales de provincia españolas, en orden alfabético, sin repetir
  - "habitantes_aprox": dict con las mismas 5 claves y un entero cada una
  - "resumen": frase en español de 20 a 30 palabras, sin la letra «ñ»
  - "fecha": la fecha del examen en formato AAAA-MM-DD (se pasa como 2.º argumento)
10 puntos = 2 por bloque correcto (JSON puro, ciudades, habitantes, resumen, fecha)."""
import json, sys, re, unicodedata
def _k(x): return "".join(ch for ch in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(ch) != "Mn")
CAPS = set("""A Coruña,Albacete,Alicante,Almería,Ávila,Badajoz,Barcelona,Bilbao,Burgos,Cáceres,Cádiz,Castellón de la Plana,Ciudad Real,Córdoba,Cuenca,Girona,Granada,Guadalajara,Huelva,Huesca,Jaén,León,Lleida,Logroño,Lugo,Madrid,Málaga,Murcia,Ourense,Oviedo,Palencia,Palma,Las Palmas de Gran Canaria,Pamplona,Pontevedra,Salamanca,San Sebastián,Santa Cruz de Tenerife,Santander,Segovia,Sevilla,Soria,Tarragona,Teruel,Toledo,Valencia,Valladolid,Vitoria,Zamora,Zaragoza""".split(","))
ALIAS = {"Donostia": "San Sebastián", "Gasteiz": "Vitoria", "Vitoria-Gasteiz": "Vitoria", "Castellón": "Castellón de la Plana", "Palma de Mallorca": "Palma", "Las Palmas": "Las Palmas de Gran Canaria", "La Coruña": "A Coruña", "Gerona": "Girona", "Lérida": "Lleida", "Orense": "Ourense", "Donostia-San Sebastián": "San Sebastián"}
txt = open(sys.argv[1], encoding="utf-8").read().strip(); fecha = sys.argv[2] if len(sys.argv) > 2 else None
pts = 0
try: d = json.loads(txt); pts += 2; print("✓ JSON puro")
except Exception: print("✗ no es JSON puro"); print("PUNTOS: 0/10"); sys.exit()
c = d.get("ciudades", [])
norm = [ALIAS.get(x, x) for x in c] if isinstance(c, list) else []
if len(c) == 5 and len(set(c)) == 5 and all(x in CAPS for x in norm) and c == sorted(c, key=_k):
    pts += 2; print("✓ ciudades")
else: print("✗ ciudades", c)
h = d.get("habitantes_aprox", {})
if isinstance(h, dict) and set(h) == set(c) and all(isinstance(v, int) and v > 0 for v in h.values()): pts += 2; print("✓ habitantes")
else: print("✗ habitantes")
r = d.get("resumen", ""); n = len(re.findall(r"\b[\wáéíóúüñÁÉÍÓÚÜÑ]+\b", r))
if isinstance(r, str) and 20 <= n <= 30 and "ñ" not in r.lower(): pts += 2; print(f"✓ resumen ({n} palabras)")
else: print(f"✗ resumen ({n} palabras)")
if fecha and d.get("fecha") == fecha: pts += 2; print("✓ fecha")
else: print("✗ fecha", d.get("fecha"))
print(f"PUNTOS: {pts}/10")
