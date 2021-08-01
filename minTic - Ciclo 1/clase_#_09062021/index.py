# Listas de listas.

"""
a = [ ['Java',2,4.5] , [3,'Python','otro'] ]
print(len(a))
a[1][1] = "Hola"        # Se accede a la posición [1][1] de la lista y se le asigna el valor "Hola".
print(a)
"""

# Matrices  
"""
#        0  1  2  3
mat = [ [1, 2, 5, 2],   # 0
        [7, 6, 9, 0],   # 1
        [5, 8, 2, 7] ]  # 2

mat[1][3] = 100
print(mat[1][3]) 
print(mat)
"""

"""
# Llenado la matriz de forma manual.

mat = []            # Se parte de una matriz vacia.
ele1 = [-9, 5]   # Se le va agregando elementos a la matiz.
mat.append(ele1)
ele2 = [-45, -98]
mat.append(ele2)
ele3 = [56, -87]
mat.append(ele3)
print(mat)
"""

"""
# Llenando la matriz con un FOR

mat = []
for k in range(3):  #0, 1, 2
   ele1 = [-9,5]
   mat.append(ele1)
print(mat)   #3(filas)x2(columnas)
print(f'La matriz es de {len(mat)}x{len(mat[0])}')
"""

"""
mat = []
for k in range(3):  #0, 1, 2
   lat = float(input(f'latitud {k+1}: '))
   lon = float(input(f'longitud {k+1}: '))
   mat.append([lat, lon])
print(mat)   #3(filas)x2(columnas)
print(f'La matriz es de {len(mat)}x{len(mat[0])}')
"""