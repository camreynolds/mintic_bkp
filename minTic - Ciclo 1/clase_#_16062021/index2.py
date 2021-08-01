# VALORES HASH - UNIDAD
# LAMINA #14

# CREAR UN ATABLA DE HASH - LAMINA #17

# LISTA DE ACCIONES QUE DEBEMOS HACER CON LA TABLA.
# inicializar(): inicializa la tabla de 100 filas 3 columnas
# almacenar(): recibe una clave, y valor y los almacena en la tabla
# busca(): recibe una clave y entrega su valor

"""
# usando numpy
import numpy as np
def inicializar():
  tabla = np.zeros((100,3)).tolist()
  return tabla
inicializar()
"""
"""
# OTRO USANDO FOR
def inicializar():
  tabla = []
  for k in range(100):
    tabla.append([0,0,0])
  return tabla

print(inicializar())
"""

# HECHO POR EL PROFESOR EN CLASE
"""
#Lista de acciones que debemos hacer con la tabla
#inicializar(): inicializo la tabla de 100 filas 3 columnas 
#almacenar(): recibe una clave y valor y los almacena en la tabla
#buscar(): recibe una clave y entrega su valor
#disponibles: variable que indica las posiciones disponibles
def inicializar():
  tabla = []
  for k in range(100):
    tabla.append([0,0,0])
    disponibles = 100
  return tabla, disponibles
def almacenar(key, valor, tabla, disponibles):
  posicion = key % 100
  if tabla[posicion][0] == 0:
    tabla[posicion][0] = 1
    tabla[posicion][1] = key
    tabla[posicion][2] = valor
  else:
    colision()
  disponibles -= 1
  return tabla, disponibles
def buscar(key, tabla):
  posicion = key % 100
  if tabla[posicion][0] == 1:
    valor = tabla[posicion][2]
  else:
    colision()
  return valor
tabla, disponibles = inicializar()
tabla, disponibles = almacenar(235, 'Python', tabla, disponibles)
tabla, disponibles = almacenar(429, 'Java', tabla, disponibles)
tabla, disponibles = almacenar(205, 'C', tabla, disponibles)
buscar(529, tabla)
"""
