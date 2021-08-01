# REPASO FUNCIONES EN PYTHON
"""
def imprime():
    print(nombre) # ambito local

# como python no encuentra la variable definida dentro del ambito local, toma la vairable de ambito global. Esto podria causar errores.
nombre = 'python' # GLOBAL
imprime()
"""

"""
def imprime():
    nombre = "java"
    print(nombre) # ambito local

# como python no encuentra la variable definida dentro del ambito local, toma la vairable de ambito global. Esto podria causar errores.
nombre = 'python' # GLOBAL
imprime()
print(nombre)
"""

"""
def imprime():
    global nombre # con la clausula "global" entonces se gener un impacto global en la variable del mismo nombre.
    print(nombre) # ambito local

nombre = 'python' # GLOBAL
imprime()
print(nombre)

"""

"""
# Funcion que recibe valores no definidos como argumento. Lo recibe como tupla.

def promedio(*valores): # Con el arterisco identifica lo que recibe como una tupla.
    print(type(valores), len(valores))
    return sum(valores)/len(valores)

resultado = promedio(2,4,6,7) #Lo recibe como una tupla, y no importa la cantidad de elementos que tenga.
print(resultado)
"""

"""
# Funcion que recibe valores no definidos como argumento. Lo recibe com diccionarios.

def datos_usuario(**valores): # Dos asteriscos indican recibe un diccionarios.
  print(type(valores), len(valores))
  for val in valores:
    print(val, valores[val])
datos_usuario(nombre='Ferney',apellido='Amaya', ID='03', cel='29876')
"""

"""
def funciones():
  v1 = int(input('Entre: '))
  v2 = int(input('Entre: '))
  suma = v1 + v2
  prom = suma/2
  return [suma, prom] # lo devuelvo como una lista al colocarle los []
resultado = []
resultado.append(funciones())
resultado.append(funciones())
print(resultado)

"""

"""
# DESMPAQUETADO - FUNCIONES
# la funcion espera dos atributos pero se le pasa empaquetado en un variable.

def funciones(v1, v2):
  suma = v1 + v2
  prom = suma/2
  return [suma, prom]
valores = [2, 3]
funciones(*valores)
"""

"""
# DESMPAQUETADO - FUNCIONES POR DICCIONARIO

def funciones(v1, v2):
  suma = v1 + v2
  prom = suma/2
  return [suma, prom]
valores = {'v1':5, 'v2':8} # LO ASOCIO A CADA ATRIBUTO UN VALOR.
funciones(**valores)
"""