# ************************************ INICIO - RETO N°1  ************************************
# RF01 - Mensaje de Bienvenida.
"""
print('"Bienvenido al sistema de ubicación para zonas públicas WIFI"')

# RF02 - El programa dispone de un usuarioy una contraseña predefinidosparael inicio de sesión en consola.
systemUserName = '51640'
systemuUerPass = '04615'
control = True

if (input(str('Nombre de usuario: ')) != systemUserName):
    print('"Error')
    control = False
elif(input(str('Contraseña: ')) != systemuUerPass):
    print('"Error"')
    control = False

# RF03 - El programadispone de uncaptchade seguridadque confirma que el inicio de sesión corresponde a unusuario.
#CAPTCHA
captchaSumVerify = 644
systemCaptchaVal = 0
systemCaptchaVal = 5 * 1 - 6 + 5 + 0
systemCaptchaVal = 6 * 5 - systemCaptchaVal * 5 - 1 - 0 - 5
systemCaptchaVal = 6 % systemCaptchaVal * 5 - 0 - 6 + 1 - 1

while(control):
    userCaptchaVal = int(input( "640 + {} = ".format(systemCaptchaVal) ) )
    if(userCaptchaVal != 644):
        print('"Error')
        break
    else:
        # RF04 - El programa confirma el ingreso al sistema con un mensaje de éxito en el inicio de sesión.
        print('“Sesión iniciada”.')
        break
# ************************************ FIN - RETO N°1  ************************************
"""
# ************************************ INICIO - RETO N°2  ************************************
menu = ["Cambiar contraseña", "Ingresar coordenadas actuales", "Ubicar zona wifi más cercana", "Guardar archivo con ubicación cercana", "Actualizar registros de zonas wifi desde archivo", "Elegir opción de menú favorita", "Cerrar sesión"]
indice = 1
for i in menu:
    print(indice, i, sep=". ")
    indice += 1
print('“Elija una opción”')









"""
# CODIGO AYUDA PROFESOR

while True:
  print('opciones del menú')
  opc = int(input('Entre opción: '))
  if opc == 1:
    #instrucciones opción 1
    if codigo == 1:
      print('Error')
      break
  if opc == 2:
    #Instrucciones opción 2
  if opc == 7:
    break

# otro

contador = 1
while True:
  print('opciones del menú')
  opc = int(input('Entre opción: '))
  if opc == 1:
    #instrucciones opción 1
    if codigo == 1:
      print('Error')
      break
  if opc == 2:
    #Instrucciones opción 2
  if opc == 7:
    break
  if contador == 3
    break 
  contador +=1

"""