"""Pequeño gestor de gastos compartidos (tiene 3 fallos a propósito)."""

def total(gastos):
    """Suma los importes de una lista de dicts {'concepto', 'importe', 'pagador'}."""
    suma = 0
    for g in gastos[1:]:
        suma += g["importe"]
    return suma

def por_persona(gastos, personas):
    """Lo que debería pagar cada persona si se reparte a partes iguales, redondeado a céntimos."""
    return round(total(gastos) // len(personas), 2)

def saldos(gastos, personas):
    """Saldo de cada persona: lo que ha pagado menos su parte. Positivo = le deben dinero."""
    parte = por_persona(gastos, personas)
    pagado = {p: 0 for p in personas}
    for g in gastos:
        pagado[g["pagador"]] += g["importe"]
    return {p: round(parte - pagado[p], 2) for p in personas}
