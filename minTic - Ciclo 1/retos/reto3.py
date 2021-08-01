import os
from typing import List

menu: List[str] = [
    'Cambiar contraseña',
    'Ingresar coordenadas actuales',
    'Ubicar zona wifi más cercana',
    'Guardar archivo con ubicación cercana',
    'Actualizar registros de zonas wifi desde archivo',
    'Elegir opción de menú favorita',
    'Cerrar sesión'
]

logged = False
Contraseña = True
coordenadas = []


def login():
    print("Bienvenido al sistema de ubicación para zonas públicas WIFI")
    Usuario = input("Nombre de usuario: ")
    success = 0
    if Usuario == "51640":
        Contraseña = input("Ingrese la contraseña: ")
        if Contraseña == "04615":
            N = (6 * 2) - (5 + 2) - ((0 * 1) + 1)  # penultimo digito (4)
            Num = int(input("captcha: 640+4="))
            if Num == 640 + N:
                print("Sesión Iniciada")
                global logged
                logged = not logged
            else:
                print("Error")
                clear()
        else:
            print("Error")
            clear()
    else:
        print("Error")
        clear()


def clear():
    if os.name in ('nt', 'dos'):
        os.system("cls")
    else:
        os.system("clear")


def imprimirMenu():
    counter = 1
    while counter >= 1 and counter <= 3:
        clear()
        for option_menu in menu:
            print(str(menu.index(option_menu) + 1) + ". " + option_menu)
        print("Elija una opción ")
        opcion = int(input())
        if opcion in (1, 2, 3, 4, 5, 6, 7):
            counter = 0
            option_choosed = menu[opcion - 1]
            if option_choosed == 'Cambiar contraseña':
                change_password(opcion)
            elif option_choosed == 'Ingresar coordenadas actuales':
                set_current_coords(opcion)
            elif option_choosed == 'Ubicar zona wifi más cercana':
                select_nearest_wifi_zone(opcion)
            elif option_choosed == 'Guardar archivo con ubicación cercana':
                save_file(opcion)
            elif option_choosed == 'Actualizar registros de zonas wifi desde archivo':
                update_records_from_file(opcion)
            elif option_choosed == 'Elegir opción de menú favorita':
                set_favorite_option()
            elif option_choosed == 'Cerrar sesión':
                close_session(0)
                break
        else:
            print('Error')
        counter += 1
    if counter > 3:
        close_session(-1)


# Funciones del menu:
def change_password(option):
    print("Usted ha elegido la opción " + str(option))
    global Contraseña
    Contraseña = input('Ingrese la contraseña actual: ')
    if Contraseña == "04615":
        confirmacion = input("confirme la contraseña: ")
    else:
        Contraseña != "04615"
        print("Error")
        close_session(-1)
    if confirmacion == Contraseña:
        nueva_contraseña = input("Ingrese la nueva contraseña")
    else:
        confirmacion != Contraseña
        print("Error")
        close_session(-1)
    if nueva_contraseña != "04615":
        Contraseña = nueva_contraseña
        imprimirMenu()
    else:
        nueva_contraseña == "04615"
        print("La nueva contraseña no puede ser igual a la contraseña actual")
        close_session(-1)


def set_current_coords(option):
    global coordenadas
    try:
        if len(coordenadas) == 0:
            coordenadasrango = []
            for i in range(3):
                latitud = float(input('Ingrese la latitud:'))
                if latitud == 0:
                    print('Error coordenada')
                    close_session(-1)
                longitud = float(input('Ingrese la longitud:'))
                if longitud == 0:
                    print('Error coordenada')
                    close_session(-1)
                coordenada = [latitud, longitud]
                coordenadasrango.append(coordenada)
            sup = 2.766
            inf = 2.548
            ori = -76.493
            occ = -76.879
            for coordenada_actual in coordenadasrango:
                if (inf < coordenada_actual[0] < sup) and (occ < coordenada_actual[1] < ori):
                    coordenadas.append(coordenada_actual)
                else:
                    print('Error coordenada')
                    close_session(-1)
            imprimirMenu()
        else:
            for i in range(3):
                index = i + 1
                coordenada = coordenadas[i]
                latitud = str(format(coordenada[0], '.3f'))
                longitud = str(format(coordenada[1], '.3f'))
                print(f'coordenada [latitud,longitud] {index} :  [\'{latitud}\', \'{longitud}\']')
            masalnorte = 0
            masalsur = 0
            for i in range(3):
                coordenada = coordenadas[i]
                coordenada_mas_al_norte = coordenadas[masalnorte]
                coordenada_mas_al_sur = coordenadas[masalsur]
                latitud = coordenada[0]
                latitud_mas_al_norte = coordenada_mas_al_norte[0]
                latitud_mas_al_sur = coordenada_mas_al_sur[0]
                if latitud >= latitud_mas_al_norte:
                    masalnorte = i
                if latitud <= latitud_mas_al_sur:
                    masalsur = i
            print(f'La coordenada {masalnorte + 1} es la que está más al norte')
            print(f'La coordenada {masalsur + 1} es la que está más al sur')
            actualizar = int(input(
                "Presione 1,2 ó 3 para actualizar la respectiva coordenada. Presione 0 para regresar al menú:"))
            if 1 <= actualizar <= 3:
                latitud = float(input('Ingrese la latitud:'))
                longitud = float(input('ingrese la longitud:'))
                coordenada = [latitud, longitud]
                sup = 2.766
                inf = 2.548
                ori = -76.493
                occ = -76.879
                if (inf < coordenada[0] < sup) and (occ < coordenada[1] < ori):
                    coordenadas[actualizar - 1] = (coordenada)
                    imprimirMenu()
                else:
                    print('Error coordenada')
                    close_session(-1)
            elif actualizar == 0:
                imprimirMenu()
            else:
                print("Error actualización")
                close_session(-1)
    except ValueError:
        print('Error coordenada')
        close_session(-1)


def select_nearest_wifi_zone(option):
    print("Usted ha elegido la opción " + str(option))
    close_session(-1)


def save_file(option):
    print("Usted ha elegido la opción " + str(option))
    close_session(-1)


def update_records_from_file(option):
    print("Usted ha elegido la opción " + str(option))
    close_session(-1)


def set_favorite_option():
    counter = 1
    while counter >= 1 and counter <= 3:
        print("Seleccione opción favorita")
        index = int(input())
        if index in (1, 2, 3, 4, 5):
            if double_check():
                favorite = menu[index - 1]
                del menu[index - 1]
                menu.insert(0, favorite)
                break
            else:
                print("Error")
                break
        else:
            print("Error")
            close_session(-1)
        counter += 1
    if counter > 3:
        close_session(-1)


def close_session(error_code):
    if (error_code != -1):
        print("Hasta pronto")
    exit()


def double_check():
    print(
        "para confirmar por favor responda: Soy un numero, y no miento, que tengo forma de asiento")
    respuesta1 = int(input())

    if (respuesta1 == 4):
        print(
            "para continuar por favor responda: Se trata de un caso extraño, pues siendo siempre el mismo vale mucho o vale nada segun el sitio en que va")
        respuesta2 = int(input())
    return respuesta1 == 4 and respuesta2 == 0


login()
if logged:
    imprimirMenu()
