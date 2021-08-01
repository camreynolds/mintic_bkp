# RECOMENDACIONES VARIAS
"""
# RECOMENDACIÓN PARA RETO #3
matriz = [[0,0],[0,0],[0,0]]
while True:
  lat = input('Latitud: ')
  if len(lat) == 0:
    print('ENTER')
  else:
    lat = float(lat)

# OTRO

#          0 1
matriz = [[0,0], #f0
          [0,0], #f1
          [0,0]] #f2
matriz[2][0] = 5
matriz
"""

# RECOMENDACIONES PARA RETO #4

#RF01

# RF02

# ORDENAR DISTANCIA Y NÚMERO DE USUARIOS.
lista = [[2, 95, 60], [2, 95, 3], [2, 50], [84, 0], [7, 56], [90, 23]]
lista.sort()
print(lista)

# RF03

"""
# 180 grados = pi radianes = 3.1416
#grados*pi/180    #de grados a radianes
#radianes*180/pi  #de radianes a grados
"""

"""
import math
math.degrees(math.pi)
math.radians(180)
"""

"""
d = []
zonas = []....
for k in range(4):
  lat = zona[k][0]
  lon = zona[k][1]
  d = ................
  d = [distancia, zona[k][2], lat, lon, k]
"""