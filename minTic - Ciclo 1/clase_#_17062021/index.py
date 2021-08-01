# CONTINUACION CLASE 16/06/2021# VALORES HASH - UNIDAD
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
    colision() #AUN NO DEFINIDA
  disponibles -= 1
  return tabla, disponibles
def buscar(key, tabla):
  posicion = key % 100
  if tabla[posicion][0] == 1:
    valor = tabla[posicion][2]
  else:
    colision() # AUN NO DEFINIDA
  return valor
tabla, disponibles = inicializar()
tabla, disponibles = almacenar(235, 'Python', tabla, disponibles)
tabla, disponibles = almacenar(429, 'Java', tabla, disponibles)
tabla, disponibles = almacenar(205, 'C', tabla, disponibles)
buscar(529, tabla)
"""

# CONTINUACION DE CLASE DEL 16/06/2021
"""
# TUPLA COMO CLAVE EN UN DICCIONARIO

dic = {('Nombre',35):'Python', 'Gracias':2}
dic[('Nombre',35)] = 'Java'
print(dic)
"""

# CLASES - LAMINA #2 DE 14
"""
class diccionario:  
  def __init__(self):
    self.tabla = []
    for k in range(100):
      self.tabla.append([0,0,0])
      self.disponibles = 100
  def almacenar(self, key, valor):
    posicion = key % 100
    if self.tabla[posicion][0] == 0:
      self.tabla[posicion][0] = 1
      self.tabla[posicion][1] = key
      self.tabla[posicion][2] = valor
    self.disponibles -= 1
  def buscar(self, key):
    posicion = key % 100
    if self.tabla[posicion][0] == 1:
      valor = self.tabla[posicion][2]
    return valor
tabla1 = diccionario()
tabla1.almacenar(237, 'Python')
tabla1.almacenar(456, 'Java')
print(tabla1.tabla)
print(tabla1.disponibles)
val = tabla1.buscar(237)
print(val)
tabla2 = diccionario()
print(tabla2.disponibles)
"""

# ARCHIVOS  - LAIMNA #1 DE 30
# USO DE BIBLIOTECA "OS"

# FUNCIÓIN BÁSICA DE PYTHON - MÉTODO "open()"
# ARCHIVOS - OBJETO FILE - LÁMINA #3 DE 30
"""
f = open('pythonTest.txt')
print(f.read(10)) # CANTIDAD DE CARACTERES A LEER
print(f.read(5))  # CANTIDAD DE CARACTERES A LEER
msg = f.read()
print(type(msg))
print(len(msg))
print(msg)
f.close()
"""
"""
f = open('pythonTest.txt')
print(f.read(10)) # CANTIDAD DE CARACTERES A LEER
print(f.read(5))  # CANTIDAD DE CARACTERES A LEER
"""
"""
f = open('pythonTest.txt')
print(f.tell()) # INDICA EN DONDE SE ENCUENTRA EL APUNTADOR AL MOMENTO DE LEER EL ARCHIVO. 
                # ARRANCA PREDETERMINADAMENTE EN LA POSICION 0.
f.read(5)
print(f.tell()) # EL APUNTADOR SE MOVIÓ CINCO (5) ESPACIOS.
f.close()
"""

"""
# MOVIENDO EL APUNTADOR

f = open('pythonTest.txt')
print(f.tell()) # INDICA EN DONDE SE ENCUENTRA EL APUNTADOR AL MOMENTO DE LEER EL ARCHIVO. 
                # ARRANCA PREDETERMINADAMENTE EN LA POSICION 0.
print(f.read(5))
print(f.seek(0)) # RETORNA EL APUNTOADOR A LA POSICIÓN CERO (0)
print(f.tell()) # ME INDICA EN QUE POSICIÓN SE ENCUENTRA EL APUNTADOR
print(f.read(5))
f.close()
"""

#from os import PRIO_PGRP

"""
f = open('pythonTest.txt')
print(f.readable()) # RETORNA "TRUE O "FALSE" HE INDICA SI EL ARCHIVO SE PUEDE LEER.
print(f.tell()) # INDICA EN DONDE SE ENCUENTRA EL APUNTADOR AL MOMENTO DE LEER EL ARCHIVO. 
                # ARRANCA PREDETERMINADAMENTE EN LA POSICION 0.
print(f.read(5))
print(f.seek(0)) # RETORNA EL APUNTOADOR A LA POSICIÓN CERO (0)
print(f.tell()) # ME INDICA EN QUE POSICIÓN SE ENCUENTRA EL APUNTADOR
print(f.read(5))
f.close()
"""

# LEER EL ARCHIVO POR LINEAS HASTA QUE ENCUENTRE UN ENTER
"""
f = open('pythonTest.txt')
print(f.readline(25)) # LEE LA CANTIDAD DE CARACTERES, SOLO RETORNA LOS CARACTERES QUE EXISTAN EN ESA LINEA.
print(f.readline()) # VACIO RETORNA LA CANTIDAD DE CARACTERES QUE HAYA EN ESA LINEA.

print(f.readlines())  # CREA UNA LISTA CON CANTIDAD DE LINEAS QUE ENCUENTRE. PARECIDO AL "split()". 
                      # RETORNA DESDE LA POSICIÓN EN LA QUE SE ENCUENTRE EL PUNTERO.
f.close()
"""

# ESCRIBIR EN EL ARCHIVO
"""
f = open('pythonTest.txt', 'a') # LA BANDERA "a" PERMITE QUE EL ARCHIVO SE PUEDA ESCRIBIR. 
                                # EN MODO "APPEND" NO SOBREESCRIBE LOS DATOS DEL ARCHIVO.
print(f.writable()) # RETORNA "TRUE" O "FALSE" DEPENDIENDO SI SE PUEDE ESCRIBIR EN EL ARCHIVO.
f.write('Esto es una nueva linea')
print(f.tell())
f.write('\nEsto es una nueva linea')
print(f.tell())
f.write('\nEsto es linea mas')
f.close()
"""

"""
# MOD "write" SOBREESCRIBE EL ARCHIVO.
f = open('pythonTest.txt', 'w')


# "r+" PERMITE EDITAR EL ARCHIVO 
f = open('pythonTest.txt', 'r+')
"""

"""
# "w" SOBREESCRIBE EL ARCHIVO COMPLETAMENTE Y EL APUNTADOR INICIA EN CERO (0) 
f = open('pythonTest.txt','w')
lista = ['0Linea1\n','1Otra linean\n','1Nueva linea\n','2nueva\n']
f.writelines(lista)
f.close()
"""
"""
# INTENTANDO LEER UNA IMAGEN (REVIZAR FUNCIONAMIENTO)
f = open('indice.png', 'rb')
print(f.read(5))
f.close()
"""

"""
# PROPIEDADES DEL OBJETO FILA
# LAMINA #12 DE 30

f = open('pythonTest.txt','rb')
print(f.closed)
print(f.mode)
print(f.name)
f.close()
print(f.closed)
"""

"""
# CERRANDO OBJECTOS DE FORMA AUTOMÁTICA

with open('pythonTest.txt','rb') as f:
    print(f.read(10))
    print(f.closed)
print(f.closed)
"""

# ANALIZAR EL SIGUIENTE CÓDIGO - LAMINA # 
# ...


# TRY, EXCEPT. Y OPEN PARA SOLICITAR NOMBRE DEL ARCHIVO.
# ...