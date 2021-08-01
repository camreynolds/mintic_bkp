precio = 501
"""
if precio < 100:    # Con poner ":" se cierra la condición.
    print("Pago E")
    print("Efectivo")       # Se debe dejar un espacio de "identación."
if precio >= 100:
    print("Pago T")
    print("tarjeta")
"""

if precio < 100:
    print("efectivo")
elif precio <= 500:
    print("tarjeta debito")
else:
    print("Tarjeta credio")
