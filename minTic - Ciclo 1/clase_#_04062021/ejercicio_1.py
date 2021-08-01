# Empleando un diccionario reemplazar en un texto las vocales 
# con tilde por vocales sin tilde.

#'Fernández' == 'Fernandez'

#print(ord('á')) # Código ASCII
#print(ord('a')) # Código ASCII

msg = 'El estudiante miŕo y saltó luego de ver su brújula'

# Para crear el diccionario
vocal = {'á': 'a', 'é':'e', 'í':'i', 'ó':'o', 'ú':'u' }

#print('á' in vocal) # Busca si el elemento de la clave está en el diccionario.
#print(vocal['á'])   # Imprime el elemento asociado a la clave.

# En python no se pueden modificar los strings, entonces creo una nueva lista y se va agregando letra por letra con sus sitituciones.
msg_nuevo = ' '

"""
for letra in msg:
    if letra in vocal:
        msg_nuevo = msg_nuevo + vocal[letra]
    else:
        msg_nuevo = msg_nuevo + letra
print(msg_nuevo)
"""
"""
# Otra forma #1.
for letra in msg:
    msg_nuevo = msg_nuevo + vocal[letra] if letra in vocal else msg_nuevo + letra
print(msg_nuevo)
"""

"""
# Otra forma #2.
for letra in msg:
    msg_nuevo += vocal[letra] if letra in vocal else letra
print(msg_nuevo)
"""

