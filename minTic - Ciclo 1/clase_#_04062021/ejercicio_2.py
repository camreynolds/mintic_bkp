# Escribir un programa que empleando diccionario simule una cesta de compra.
# Emplear un menú para: 
# 1) Desplegar los artículos disponibles en la tienda, y añadir uno a la cesta.
# 2) desplegar artículos de la cesta y el costo total.
# 3) salir

# tienda = 1:[nombre_articulo, precio]
# carro = nombre : precio

"""
menu = '1.Seleccionar un articulo\n2.Ver carrito\n3.Salir'
tienda = { 1:['camisa', 20000], 2:['huevos', 1800], 3:['huevos', 10000], 4:['jabon', 3000] }
carro = {}
costo_total = 0
print(tienda)

while True:
    print(menu)
    opc = int(input(' Seleccione una ópcion: '))
    if opc == 1:
        # Desplegamos árticulos disponibles.
        for item in tienda:
            print(item, '.', tienda[item][0], ' $',tienda[item][1],sep='' )
        # Usuario selecciona el árticulo.
        art = int(input(' Introduzca el ID del árticulo: '))
        # Añadir el árticulo al carro.
        carro[tienda[art][0]] = tienda[art][1]
        costo_total += tienda[art][1]
    elif opc == 2:
        print('\nCanasta:')
        for item in carro:
            print(item, ' $', carro[item], sep='')
            print(' Costo total : $', costo_total)
    else:
        break
"""

# Otro. # Hecho por el profesor.
# carro = nombre : [precio_unitario, numero_elementos]
menu = '1.Seleccionar artículo\n2.Ver carrito\n3.Salir'
tienda={1:['camisa',20000],2:['huevos',1800],3:['pan',10000],4:['jabón',3000]}
carro={}
costo_total = 0
while True:
  print(menu)
  opc = int(input('   Entre una opción: '))
  if opc == 1:
    #Desplegamos artículos disponibles
    for item in tienda:
      print(item,'. ',tienda[item][0],' $',tienda[item][1],sep='')
    #Usuario selecciona el artículo
    art = int(input('  Entre el ID del artículo'))
    #Añadir el artículo al carro
    nombre = tienda[art][0]
    if nombre in carro:
      costo = carro[nombre][0]
      items = carro[nombre][1] + 1
      carro[nombre] = [costo, items]
    else:
      costo = tienda[art][1]      
      carro[nombre] = [costo, 1]
    costo_total += costo      
  elif opc == 2:
    print('\nCanasta:')
    for item in carro:
       print(item,' $',carro[item][0],'cantidad: ',carro[item][1],sep='')
    print('  Costo total : $', costo_total)
  else:
    break