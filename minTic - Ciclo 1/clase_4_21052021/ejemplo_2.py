"""
# Ejemplo
print(10/3)
print(10//3)
print(10%3)
"""

numero = int(input("Introduzca un númeo entero: "))
residuo = numero % 2
if residuo == 0:
    print("número par")
else:
    print("número impar")

if numero > 0:
    print("número positivo")
elif numero < 0:
    print("número negativo")
else:
    print("ni positivo ni negativo")