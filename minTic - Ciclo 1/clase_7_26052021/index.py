"""
lista = ["pthon", 2, 2.5, (2,3,"casa")]
tupla = ("Python", 2, 2.5, [2, 3, "casa_tupla"])
ultimo_tupla = tupla[3]

print(lista[3][0])
print(lista[3][1])
print(lista[3][2])
print(tupla[3][0])
print(tupla[3][1])
print(tupla[3][2])
print(ultimo_tupla[0])  
print(ultimo_tupla[-1]) # Se puede indexar de atrás hacia adelante
print(len(tupla))       # longitud de la tupla
print(len(tupla) - 1)


# Empleando "for", encontrar el valor mayor de una lista. Sin usar sort. 
# lista de prueba: [1, 5, 7, 8, 70, 23]

lista = [1, 5, 7, 8, 70, 23]
mayor = lista[0]
for val in lista:
    if val > mayor:
        mayor = val
print(mayor)
print("----------")
#usando sort()
lista.sort(reverse = True)
print(lista[0])

lista = [-1, -5, -7, -8, -70, -23]
mayor = lista[0]
for val in lista:
    if val > mayor:
        mayor = val
print(mayor)


lista = ["piña", "aguacate", "lima", "mango"]
for i in lista:
    print(len(i))



tupla = (34, 7, 10, 12, 45, 64, 31)
for i in tupla:
    if i%2 == 0:
        print(i)


usuarios = ["INES Gomez", "FERNEY aMaYa", "irma ruiz", "ALEJANDRO AMAYA"]
buscar = "amaya"
for i in usuarios:
    if buscar.upper() in i.upper():
        print(i)
        

#Codificacion Cesar
car = "A"
car_des = ord(car) + 3
print(car_des)
print(chr(car_des))
"""
texto = "Camilo".upper()
mov = 3
aux = ""
for i in texto:
    aux =  aux + chr(ord(i) + mov)
print(aux)

aux1 = ""
for i in aux:
    aux1 = aux1 + chr(ord(i) - mov)
print(aux1)
