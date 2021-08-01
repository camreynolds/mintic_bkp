##Diccionarios
# - No permiten duplicados en la clave.
# - Se pueden cambiar sus elementos. En duplas, y listas no.
# - Puede contener cualquier tipo de datos.
# - Es una colección de parejas de objetos.
# - Duplas con ()
# - Listas con []
# - Diccionario con {}
# - La clave no puede ser una lista.
# - Un dicconario no es ordenado. Depende del IDE en donde se corra.


#diccionario = {'primero': 45.7, 1:'python', 3: [3,2], 5: (4.5) } #llaves / Aquí hay 3 elemntos en el diccionacio.
#print(diccionario)

# Como accedo a un elemnto a través de una clave.
diccionario = {'primero': 45.7, 
                1:'python', 
                3: [3,2] }
print(diccionario['primero'])
print(diccionario[1])
print(diccionario[3])

# Como se inserta un elemento al diccionario.

diccionario['otra clave'] = 'valor de la clave'
print(diccionario)
print(diccionario.values())
print(diccionario.items())
print(diccionario.keys())

# Borrar un elemento del diccionario. Se necesita indicar la clave.

print(diccionario.pop('primero'))