#Python "del" keyword Aplica para cualquier objeto en python

"""
lista = [3, 10.45, 87, 98.0987, 3.234]
del lista[2]
print(lista)
"""

"""
#los strings son inmutables.
msg = 'Hola mundo'
#del msg    
#del msg[4]
print(msg)
"""

"""
# En listas

lista = [0, 'hola', [2,3,4], ['si','no'],'esta']
#lista[0:2] = [2]  # [0:2] asigna el rango que se desea borrar y se reemplaze por el [2]
#lista[0:3] = ['1','2']
#lista[0:3]
#lista[0:2] = 2 # Este genera un error. Para reemplazar un rango se debe asignar una lista.
#lista[1] = 2
#print(lista[::2] ) #recorre la lista de 2 en 2
#lista[::2] = 'sin' # Como se va a reemplazar tres posiciones se necesitan 3 caracteres.
lista[::2] = ['perro', 'gato', 'loro']
print(lista)
"""

"""
# LISTAS DE DICCIONARIOS.

cars = [
    {'car':'Ford','year':2005},    
    {'car':'Mitsubishi','year':2000},
    {'car':'BMW','year':2019},   
    {'car':'VW','year':2011}    
]

print(cars[1]['year']) # Acceder a valores del diccinario dentro de la lista.
cars[1]['year'] = 2021 # Asignar valores del diccinario dentro de la lista.
print(cars[1]['year'])

cars[1]['puertas'] = 4 # Asigno una nueva clave/valor a un elemento del diccionario.
print(cars)
"""

# FUNCIONES APLICADAS A LISTAS
# https://www.w3schools.com/python/python_ref_functions.asp

"""
# Uso de funcion max()
lista1 = [1, 56, 2.3, 98, 453]
lista2 = ['sert', '34', 'Python', '?pl.,']
lista3 = [1, 3, 4, 'str', 'Python']

max()

# Uso de funcion min()
lista1 = [1, 56, 2.3, 98, 453]
lista2 = ['sert', '34', 'Python', '?pl.,']
lista3 = [1, 3, 4, 'str', 'Python']

min()
"""
"""
# Uso de funcion next(). Cambia de apuntador cada vez que se ejecuta a traves de un elemneto iterable.
lista1 = [1, 56, 2.3, 98, 453]
lista2 = ['sert', '34', 'Python', '?pl.,']
lista3 = [1, 3, 4, 'str', 'Python']

y = next(lista1)
print(y)
y = next(lista2)
print(y)
y = next(lista3)
print(y)

mylist=iter(["apple","banana","cherry"])
x = next(mylist)
print(x)
x = next(mylist)
print(x)
x = next(mylist)
print(x)
"""

"""
# Uso de funcion sorted().
lista1 = [1, 56, 2.3, 98, 453]
lista2 = ['sert', '34', 'Python', '?pl.,']
#lista3 = [1, 3, 4, 'str', 'Python']
print(sorted(lista1))
print(sorted(lista2))
#print(sorted(lista3))
"""

"""
# Uso de funcion zip().
a = ["John", "Charles", "Mike"]
b = ["Jenny", "Christy", "Monica"]
c = [3.5, 4.3, 5.0]

x = zip(a, b, c) 
print(type(x))

for e1, e2, e3 in x:
    print(e1,e2,e3)
"""

# MATRICES  
# ARREGLOS / DIMENSIONES
# Ejemplo Usain Bolt
# ...

# Matrice en Python (numpy libreria)