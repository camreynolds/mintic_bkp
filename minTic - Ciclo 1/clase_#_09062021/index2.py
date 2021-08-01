"""
lista = [3, 4, 5]
print(lista.count(3))
print(len(lista))
"""

## MÉTODOS PARA STRINGS
"""
# Uso del método "count()"
txt = "I love apples, apple are my favorite fruit"
x = txt.count("apple", 10, 24)
print(x)
"""
"""
# Uso del método find()
txt = "Hello, welcome to my world welcome" 
x = txt.find("welcome", 13)
print(x)

# Uso del método index() funciona igual que find() solo que genera una exepcion.
txt = "Hello, welcome to my world welcome" 
x = txt.index("welcome", 13)
print(x)
"""

"""
# Uso del método replace()
txt = "Hello, welcome to my world welcome" 
x = txt.replace("welcome", "bien")
print(x)

txt = "Hello, welcome to my world welcome" 
x = txt.replace("welcome", "bien", 1)
print(x)
"""

"""
# Uso del método split() convierte el string en lista
txt = "Hello, welcome to my world welcome" 
x = txt.split()
print(x)

txt = "Hello, welcome to my world welcome" 
x = txt.split('e')
print(x)

txt = "Hello.\nWelcome to my\nWorld welcome"
x = txt.split('\n',3)
y = txt.splitlines()
z = txt.splitlines(True)
c = txt.splitlines(False)
print(x,y,z,c)
"""

"""
# Uso del método join()

txt = "Hello, welcome to my world welcome" 
x = txt.split('welcome')
print(x)
print('ELEMENTO DE UNION'.join(x))
"""

"""
# Uso del método maketrans()

txt = "Hi Sam!"
x = "mSa"
y = "eJo"
mytable = txt.maketrans(x, y)
print(mytable)
print(txt.translate(mytable))
"""


## MÉTODOS PARA LISTAS

"""
# Uso del método clear()
lista = [0.87, 3.4]
print(lista)
lista.clear()
print(lista)
"""

"""
# Uso del método copy()
# Aquí se comparte la copia en la misma posición de memoria.
lista = [[1,2], [5,4]]
otra = lista.copy()     # Funciona para una lista simple
print(lista[0] is otra[0])
otra[0].append(100)
print(lista)

# Aquí se comparte la copia en la misma posición de memoria.
lista = [[1,2], [5,4]]
import copy
otra = copy.deepcopy(lista) # Debe usarse en lista de listas.
print(lista[0] is otra[0])
"""

# Uso del método count()
lista = [1,2,8,9,8]
print(lista.count(8))

# Uso del método extend()
lista.extend(['a', 'b'])
print(lista)

# Uso del método index()
print(lista.index(9))

# Uso del método insert()
lista.insert(3, 'f')
print(lista)

# Uso del método reverse()
lista.reverse()
print(lista)

# Uso del método pop() hay que indicarle en cual posición se va a realizar le remoción.
lista.pop(4)

# Uso del método remove() se le indica el valor a remover.
lista.remove('a')