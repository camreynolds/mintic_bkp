"""
dic = {'Nombre':'Ferney','Apellido':'Amaya','ID':98,}
with open('Diccionario.txt','w') as f:
    f.write(str(dic))
18:15
with open('Diccionario.txt','r') as f:
    dic_a = eval(f.read())
print(dic_a)





18:17
class rectangulo:
  lado1 = 4
  lado2 = 6
r1 = rectangulo()
r1.lado1
18:19
class rectangulo:
  def __init__(self):
    self.lado1 = 4
    self.lado2 = 6
r1 = rectangulo()
r1.lado1
18:20
class rectangulo:
  def __init__(self, l1, l2):
    self.lado1 = l1
    self.lado2 = l2
r1 = rectangulo(4,8)
r1.lado1
"""

"""
class rectangulo:
  def __init__(self, l1, l2):
    self.lado1 = l1
    self.lado2 = l2
    self.area = None
    self.perim = None
  def farea(self):
    self.area = self.lado1 * self.lado2
  def fperim(self):
    self.perim = 2*self.lado1 + 2*self.lado2
  def flado1(self, l1):
    self.lado1 = l1
  def flado2(self, l2):
    self.lado2 = l2
r1 = rectangulo(4,8)
r1.farea()
r1.fperim()
print(r1.lado1, r1.lado2, r1.area, r1.perim)
"""

### FUNCINES DE ALTO ORDEN
# USAN UNA FUNCIÓN COMO PARÁMETRO DE ENTRADA.

# FUNCIÓN map(). RETORNA LA LONGITUD DE CADA UNO DE LOS ELEMENTOS DE LA TUPLA.
"""
tupla = ('apple', 'banana', 'cherry', 'len)
def myfunc(n):
  return len(n)

print(list(map(myfunc, tupla)))

### IGUAL QUE LA ANTERIOR PERO TRASFORMADA A FUNCIÓN lambda()
tup = ('apple', 'banana', 'cherry', 'lem')
print(list(map(lambda x: len(x), tup)))
"""

# FUNCIÓN sorted().
"""
a = (1, 11, 2)
x = sorted(a)
print(x)

# LO MISMO PERO CON lambda()
ids = ['id1','id2','id30','id3','id22','id100']
print(sorted(ids))
ids_orden = sorted(ids, key=lambda x: int(x[2:]))
print(ids_orden)
"""

"""
### DECORADORES

def some_decorator(f):
    def wraps(*args):
        print(f"Calling function '{f.__name__}'")
        return f(args)
    return wraps
@some_decorator
def decorated_function(x):
    print(f"With argument '{x}'")
"""

### LIST COMPREHENSION
"""
# FORMA #1 - REALIZA UNA ACCIÓN SOBRE EL ELEMENTO ANTES DE AGREGARLO A LA NUEVA LISTA.
frutas = ['banano', 'naranja', 'pera', 'limón']
nueva = [x.capitalize() for x in frutas if 'p' in x]
print(nueva)
"""

"""
# FORMA #2 - 
y = 4
nueva = [2*x+y for x in range(10) if x < 5]
print(nueva)
"""

"""
# FORMA #3 - FOR DENTRO DE OTRO FOR (FOR ANIDADO EN UNA LISTA POR COMPREHENSION)

print([(x,y) for x in range(1,6) for y in range (3,6)])
"""

# FUNCIÓN zip() EMPAQUETA LISTAS.
print([x for x in zip(range(1,5), range(3,6))])