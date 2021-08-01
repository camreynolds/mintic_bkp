# RF01 - Mensaje de Bienvenida.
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