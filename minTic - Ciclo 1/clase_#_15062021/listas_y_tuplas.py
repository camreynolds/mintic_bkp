# DICCIONARIOS VACIOS
"""
dic = {}
diccionario = dict()
"""

"""
# NUMERO DE PARES DE UN DICCIONARIO SIN TENER QUE RECORRERLO
dic = {1:7, 2:6}
len(dic)
"""

"""
# TUPLA DE UN SOLO ELEMENTO
tupla = (1,)
print(type(tupla))
"""

"""
# CONVERTIR CADENA DE CARACTERES EN TUPLA

tupla = tuple("Hola")
print(tupla)
"""

"""
# CONCATENAR UN VALOR A LA TUPLA
tupla = (1,2,3,4)
tupla = tupla + (5,) # CONCATENAR UN VALOR A LA TUPLA
print(tupla)
"""

"""
# ELIMINAR UN ELEMENTO DE LA TUPLA

tupla = (1,2,3,4)
tupla = tupla[0:3]
# tupla = tupla[:-1]  # Otra forma
print(tupla)
"""

"""
#EJEPMO DE ALGORITMO PARA ORDENAR POR LONGITUD DE PALABRA
txt = 'Pero esdrújula que luz camisa se deja montaña a ver alli'
palabras = txt.split()
t = list()
for palabra in palabras:
  t.append((len(palabra), palabra))
t.sort(reverse=True) # ORDENA DE MAYOR A MENOR
res = list()
for longitud, palabra in t:
  res.append(palabra)
print(res)
"""

"""
# FUNCION SORT(). OTRA FORMA DE ORDENAR CON SORT().

def otraFunc(e):
  return len(e)
txt = 'Pero esdrújula que luz deja montaña a ver alli'
palabras = txt.split()
palabras.sort(key=otraFunc, reverse=True) # "key" recibe el criterio de ordenamiento definido por la funcion "otraFunc"
print(palabras)
"""

"""
# ORDEN SEGÚNN LA CANTIDAD DE VOCALES EN CADA PALABRA
def otraFunc(e):  #contar las vocales
  contador = 0
  for letra in e:
    if letra in 'aeiou':
      contador +=1
  return contador
txt = 'Pero esdrujula que luz deja montaña a ver alli'
palabras = txt.split()
palabras.sort(key=otraFunc, reverse=True)
print(palabras)
"""

"""
# TUPLAS - ASIGNACION MULTIPLE

a = 2
b = 5
a, b = b, a
print(a,b)

a = 2
b = 5
a, b = b + 5 , a
print(a,b)

tupla = ('java', 'python')
(x,y) = tupla
print(tupla)
"""

"""
# VALORES HASH - CALCULAR EL VALOR "HASH" DE UN CONTENIDO. EL HASH ES IRREVERSIBLE.

print(hash('Python'))
msg = 'Python'
print(hash(msg))

# ESTO GENERA UNA COLISIÓN. ES DECIR DATOS DISTINTOS GENERAN EL MISMO VALOR HASH.
print(hash(-1))
print(hash(-2))
"""

"""
# PYTHON LE CALCULA AUTOMATICAMENTE EL HASH A : BOOT, INT, FLOAT, STRING, UNOCODE, TUPLA.
# NO HASHEABLES: LIST, SET, DICT, BYTEARRAY

print(hash(3), hash(3,4) ) # CORREJIR ESTE CÓDIGO
"""

# VALORES HASH - UTILIDAD (LAMINA #14)
# LAS TUPLAS POR SER INVARIABLES SE PUEDE CALCULAR EL HASH PORQUE NO CAMBIA SU VALOR. AL CONTRARIO DE LAS LISTAS.
