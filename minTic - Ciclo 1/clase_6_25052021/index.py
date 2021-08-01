"""
num = 0
while num !=5:
    num = int(input("Ingresar numero:" ))
    print("Errado")

print("Número correcto")

while True:
    car = input("Entre s para continue, n break ")
    if car == "s":

# For en python (iteración a través de una cadena).
cadena = "hola"
for c in cadena:
    print(c)

# For en python (iteración a través de una lista).
lista = ["carlos", "valeria", "ruben", "hola"]
for c in lista:
    print(c)

lista = [1, 2, 4, 6, 8, 10]
for c in lista:
    print(c)
"""

diccionario = {
    "carro": "verde",
    "casa": "roja",
    "silla": "amarilla"
}

for i in diccionario:
    print(i)

for i in diccionario:
    print(i, diccionario[i])