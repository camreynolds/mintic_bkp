# FUNCIONES
"""
def imprimir():
    '''Doc string'''
    print('Mi primera función en python')

imprimir()
"""

"""
# COMO PASAR PARAMETROS, Y COMO LOS ENTREGA LA FUNCIÓN
def resta(a,b):
    c = a - b
    return c

print(resta(5,3))


def resta(a, b):
  c = a - b
  return c
resultado = resta(5, 3)
print(type (resultado))
print(resultado)

def resta(a, b):
  c = a - b
  return c, a, b
r1, r2, r3 = resta(5, 3)
print(type(r1))
print(r1, r2, r3)
"""

# PARAMETROS PREDEFINIDOS EN LA FUNCIÓN

"""
# AMBITOS DE LAS VARIABLES EN LAS FUNCIONES
def imprime():
    nombre = 'python'
    print(nombre)

nombre = 'java'
imprime()
print(nombre) # La variable "nombre" esta fuera de su ámbito.

def imprime():
  global nombre
  nombre = 'Python'
  print(nombre)
nombre = 'Java'  #GLOBAL
imprime()        #
print(nombre)    #Python, Java
"""

"""
# ARGUMENTOS ARBITRARIOS *args PALABRAS CLAVES ARBITRARIAS **kwargs
def my_function(*kids):
  print(type(kids))
  for k in kids:
    print(k)
my_function('Emil', 'Tobias', 'Linus')


def my_function(**kids):
  print(type(kids))
  print(kids)
  for k in kids:
    print(k)
my_function(name='Emil', lname='Tobias')
"""

"""
# DESEMPAQUETADO DE PARAMETROS

def funciones(v1, v2, v3):
  suma = v1 + v2 + v3
  prom = suma/3
  return suma, prom
valores = [5, 3, 2]
resultado = funciones(*valores)
print(resultado)
19:45
def funciones(v1, v2, v3):
  suma = (v1 - v2)*v3
  prom = suma/3
  return suma, prom
valores = {'v2':5, 'v3':5, 'v1':10}
resultado = funciones(**valores)
print(resultado)
"""

# FUNCION callable()

# XXXXXX
"""
def imprimir():
  print('Funcion imprimir')
def otra():
  print('Función otra')
func = 'otra'
if func in locals():
  locals()[func]()
"""

# DEFINE LA FUNCIŃO A EJECUTAR EN EL MOMENTO DE EJECUCIÓN.
def imprimir():
  print('Funcion imprimir')
def otra():
  print('Función otra')
func = input('Entre el nombre de la función a ejecutar: ')
if func in locals():
  locals()[func]()
else:
  print('Esa función no ha sido definida')