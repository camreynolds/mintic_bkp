"""
numero = int(input("Escriba un número: "))
estado = "El número es positivo" if (numero > 0) else "El número es negativo"
print(estado)


numero = int(input("Escriba unnúmero: "))
estado = ("negativo", "positivo")[numero > 0]
print(estado)


# Listas indexadas
a = "Hola mundo"
print(a[2])
print(a[-2]) #Contgeo desde el final hacia el inicio.
print(a[0:7]) #Dese el cero a la posicion 6
print(a[:7]) #Dese el cero a la posicion 6 (otra notacion)
print(a[0:9:2]) # Dese la posición cero hasta la 8 y avanzo de 2 en 2


# 
print(sorted("567"))
print(sorted("567", reverse=True))


numero = input("introduzca un número . signo (+ o -) y 3 digitos: ")
signo = numero[0]
if signo == "+":
    num_o = sorted(numero[1:], reverse = True)
else:
    num_o = sorted(numero[1:], reverse = False)
num_final = signo + "".join(num_o)
print(num_final)


## Diccionarios
diccionario = {
    "carro" : "sustantivo",
    "casa" : "sustantivo",
    "saltar" : "verbo",
    "correr" : "verbo",
    "la" : "articulo"
}

print (diccionario["carro"])

for clave in diccionario: ## Este ciclo me permite imprimir todas las claves del diccionario
    print(clave)

for clave in diccionario: ## Este ciclo me permite imprimir todas las claves del diccionario
    print(clave) if diccionario[clave] == "sustantivo" else print("")

print(diccionario)
print("jugar" in diccionario)
print("correr" in diccionario)
"""

nombre_apellido = ["Carlos Andrade", "Julio Moreno", "Lina Duque", "Juan Gutierrez"]
cedula = ["0345", "567", "876", "521"]
edad = ["40", "20", "85", "44"]
buscar = "Julio Moreno"
pos = nombre_apellido.index(buscar)
print(cedula[pos])
print(edad[pos])


