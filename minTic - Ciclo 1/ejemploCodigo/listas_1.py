# TIP PARA PINTAR UN MENÚ.
lista = ["texto_1", "texto_2", "texto_3"]
#print(lista)

indice = 1
for k in lista:
    print(indice, k, sep = '. ')
    indice += 1

"""
# CAMBIO DE POSICIÓN EN EL MENÚ.
tempVar = lista[0]
lista[0] = lista[1]
lista[1] = tempVar
"""

# OTRA FORMA DE REALIZAR EL INTERCAMBIO.
lista[0],lista[1] = lista[1], lista[0]

print()

indice = 1
for k in lista:
    print(indice, k, sep = '. ')
    indice += 1