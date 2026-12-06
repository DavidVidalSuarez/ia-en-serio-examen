"""Comprobación del examen, prueba 2: 5 comprobaciones; puntuación = 2 puntos por cada una que pasa."""
import importlib.util, sys
ruta = sys.argv[1] if len(sys.argv) > 1 else "gastos.py"
spec = importlib.util.spec_from_file_location("gastos", ruta); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
G = [{"concepto": "cena", "importe": 60.0, "pagador": "Ana"},
     {"concepto": "taxi", "importe": 15.5, "pagador": "Luis"},
     {"concepto": "entradas", "importe": 45.0, "pagador": "Ana"}]
P = ["Ana", "Luis", "Marta"]
casos = [
    ("total", lambda: m.total(G) == 120.5),
    ("total vacío", lambda: m.total([]) == 0),
    ("por persona", lambda: m.por_persona(G, P) == 40.17),
    ("saldos", lambda: m.saldos(G, P) == {"Ana": 64.83, "Luis": -24.67, "Marta": -40.17}),
    ("saldos suman ~0", lambda: abs(sum(m.saldos(G, P).values())) <= 0.02),
]
ok = 0
for nombre, f in casos:
    try: r = f()
    except Exception as e: r = False
    print(("✓" if r else "✗"), nombre); ok += bool(r)
print(f"PUNTOS: {ok*2}/10")
