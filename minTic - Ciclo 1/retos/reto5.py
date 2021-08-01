# Carlos Alberto Velez Abderrashman
# Curso 202150-51640
# Programa reto1.py

def distancia(lat1, lon1, lat2, lon2):
    """Funcion para calcular distancia haversine"""
    rad=math.pi/180
    dlat=lat2-lat1
    dlon=lon2-lon1
    R=6372.795477598
    a=(math.sin(rad*dlat/2))**2 + math.cos(rad*lat1)*math.cos(rad*lat2)*(math.sin(rad*dlon/2))**2
    distancia=2*R*math.asin(math.sqrt(a))
    return distancia

def ubicacion(lat1, lon1, lat2, lon2):
    """Funcion para orientar al usuario"""
    # Orientacion Latitud
    lat_o = 0
    if lat1 > lat2:
        lat_o = "norte"
    else:
        lat_o = "sur"
    # Orientacion Longitud
    lon_o = 0
    if lon1 > lon2:
        lon_o = "oriente"
    else:
        lon_o = "occidente"
    return (lat_o, lon_o)

def tiempo_pro(dist_zwf):
    """Funcion para Calcular Tirmpo Promedio"""
    tbus = 16.67
    tmoto = 19.44
    tbus_pro = dist_zwf/tbus
    tmoto_pro = dist_zwf/tmoto
    return( tbus_pro, tmoto_pro)

# RF 01 reto1.py

print("Bienvenido al sistema de ubicación para zonas públicas WIFI")

# RF 02 reto1.py

login = str(input("Ingrese su Login: "))
curso = "51640"
if login != curso:
    print("Error")
    exit(0)
else:
    pass

password = str(input("Ingrese su Password: "))
inverso = "04615"
if password != inverso:
    print("Error")
    exit(0)
else:
    pass

# RF 03 reto1.py

penultimo = ((6*0)+(5)-(1))
codigo = 640
captcha = penultimo + codigo

print(codigo, end = '') , print(" + ", end = '') , print(penultimo, end = '') , print("=")

captcha_in = int(input("Cual es el resultado: "))

if captcha_in != captcha:
    print("Error") 
    exit(0)
else:
    print("Sesión iniciada")

# RF 04 reto1.py

print("Sesión iniciada") 
#exit(0)

# Carlos Alberto Velez Abderrashman
# Curso 202150-51640
# Programa reto2.py

import os
intentos = 0
opcion_input = 0

#lista = []
ii = 0
iii = 0


list = ["Cambiar contraseña", "Ingresar coordenadas actuales" , "Ubicar zona wifi más cercana" , 
    "Guardar archivo con ubicación cercana" , "Actualizar registros de zonas wifi desde archivo", 
    "Elegir opción de menú favorita" , "Cerrar sesión"]


while intentos<3:
    
    
    temp = list[0]

    numerador = 1
    for k in list:
        print(numerador, ".",  k)
        numerador += 1

    #opcion = [ "1" , "2" , "3" , "4" , "5" , "6" , "7"]
    menu_opcion_1 = "1"
    menu_opcion_2 = "2"
    menu_opcion_3 = "3"
    menu_opcion_4 = "4"
    menu_opcion_5 = "5"
    menu_opcion_6 = "6"
    menu_opcion_7 = "7"
    opcion = [menu_opcion_1, menu_opcion_2, menu_opcion_3, menu_opcion_4, menu_opcion_5, menu_opcion_6, menu_opcion_7]
    opcion_input = str(input("Elija una opción: "))

   
    if opcion_input in opcion:
        if opcion_input == menu_opcion_1:
            print(f"Usted ha elegido la opción ",menu_opcion_1)
            verifica = str(input("Suministre su contraseña Actual: "))
            if verifica != inverso:
                print("Error") 
                exit(0)
            else:
                pass

            while True:
                nueva = str(input("Nueva Contraseña: "))
                if nueva != inverso:
                    inverso = nueva
                    break
                else:
                    pass

                if nueva == inverso:    
                    print("La nueva contraseña no puede ser igual a la anterior")
                else:
                    pass
            #break
        
        if opcion_input == menu_opcion_2:
            print(f"Usted ha elegido la opción ", menu_opcion_2)

            # Cajibio, Cauca
            # latitud : Sup: 2.766 - Inf:2.548
            # longitud: Or:-76.493 - Occ:-76.879

            # Llenado de Coordenadas Iniciales

            lista = []
            while True:
                if ii == 0:
                    # Coordenada latitud trabajo
                    lt_tra = input("Ingrese Coordenada de Latitud del Trabajo: ")
                        
                    if len(lt_tra) <= 0:
                        print("Error")
                        exit(0)
                    else:
                        lt_trabajo = float(lt_tra)
                            
                    if 2.766 <= lt_trabajo:
                        print("Error coordenada") 
                        exit(0)
                    elif lt_trabajo <= 2.548:
                        print("Error coordenada") 
                        exit(0)
                    else:
                        lt_trabajo = lt_trabajo
                        pass
                    
                    # Coordenada longitud trabajo
                    lo_tra = input("Ingrese Coordenada de Longitud del Trabajo: ")

                    if len(lo_tra) <= 0:
                        print("Error")
                        exit(0)
                    else:
                        lo_trabajo = float(lo_tra)

                    if -76.493 <= lo_trabajo:
                        print("Error coordenada") 
                        exit(0)
                    elif lo_trabajo <= -76.879:
                        print("Error coordenada") 
                        exit(0)
                    else:
                        lo_trabajo = lo_trabajo
                        pass
                    trabajo = [lt_trabajo,lo_trabajo]

                    # Coordenada latitud casa
                    lt_cas = input("Ingrese Coordenada de Latitud del Casa: ")

                    if len(lt_cas) <= 0:
                        print("Error")
                        exit(0)
                    else:
                        lt_casa = float(lt_cas)

                    if 2.766 <= lt_casa:
                        print("Error coordenada") 
                        exit(0)
                    elif lt_casa <= 2.548:
                        print("Error coordenada") 
                        exit(0)
                    else:
                        lt_casa = lt_casa
                        pass
                        
                    # Coordenada longitud casa
                    lo_cas = input("Ingrese Coordenada de Longitud del Casa: ")

                    if len(lo_cas) <= 0:
                        print("Error")
                        exit(0)
                    else:
                        lo_casa = float(lo_cas)

                    if -76.493 <= lo_casa:
                        print("Error") 
                        exit(0)
                    elif lo_casa <= -76.879:
                        print("Error") 
                        exit(0)
                    else:
                        lo_casa = lo_casa
                        pass
                    casa    = [lt_casa,lo_casa]

                    # Coordenada latitud parque
                    lt_par = input("Ingrese Coordenada de Latitud del Parque: ")
                        
                    if len(lt_par) <= 0:
                        print("Error")
                        exit(0)
                    else:
                        lt_parque = float(lt_par)

                    if 2.766 <= lt_parque:
                        print("Error") 
                        exit(0)
                    elif lt_parque <= 2.548:
                        print("Error") 
                        exit(0)
                    else:
                        lt_parque = lt_parque
                        pass

                    # Coordenada longitud parque
                    lo_par = input("Ingrese Coordenada de Longitud del Parque: ")

                    if len(lo_par) <= 0:
                        print("Error")
                        exit(0)
                    else:
                        lo_parque = float(lo_par)

                    if -76.493 <= lo_parque:
                        print("Error") 
                        exit(0)
                    elif lo_parque <= -76.879:
                        print("Error") 
                        exit(0)
                    else:
                        lo_parque = lo_parque
                        pass
                    parque  = [lt_parque,lo_parque]

                    ii=ii+1

                    break
                                                      
                else:
                    os.system ("cls")  
                    lista = [trabajo, casa, parque]
                    print(f"coordenada [latitud,longitud] 1 :" , "[ '", lt_trabajo, " , ", lo_trabajo, "']")
                    print(f"coordenada [latitud,longitud] 2 :" , "[ '", lt_casa, " , ", lo_casa, "']")
                    print(f"coordenada [latitud,longitud] 2 :" , "[ '", lt_parque, " , ", lo_parque, "']")

                    list_norte = [lt_trabajo , lt_casa , lt_parque]

                    list_norte_copia = list_norte.copy()
                    list_norte.sort()

                    norte = list_norte_copia.index(list_norte[2])
                    norte = int(norte) + 1
                    sur = list_norte_copia.index(list_norte[0])
                    sur = int(sur) + 1

                    print(f"La coordenada " , norte , " es la que esta mas al norte")
                    print(f"La coordenada " , sur ,   " es la que esta mas al sur")

                    opcion_co = [ "0" , "1" , "2" , "3" ]
                    print("Presione 1,2 o 3 para actualizar la respectiva coordenadas")
                    opcion_input_co = str(input("presione 0 para regresar al menu "))

                    while opcion_input_co in opcion_co:
                        
                        if opcion_input_co == "1":
                            # Coordenada latitud trabajo
                            lt_tra = input("Ingrese Coordenada de Latitud del Trabajo: ")
                            
                            if len(lt_tra) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                lt_trabajo = float(lt_tra)

                            if 2.766 <= lt_trabajo:
                                print("Error coordenada") 
                                exit(0)
                            elif lt_trabajo <= 2.548:
                                print("Error coordenada") 
                                exit(0)
                            else:
                                lt_trabajo = lt_trabajo
                                pass
                                
                            # Coordenada longitud trabajo
                            lo_tra = input("Ingrese Coordenada de Longitud del Trabajo: ")

                            if len(lo_tra) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                lo_trabajo = float(lo_tra)
                            
                            if -76.493 <= lo_trabajo:
                                print("Error coordenada") 
                                exit(0)
                            elif lo_trabajo <= -76.879:
                                print("Error coordenada") 
                                exit(0)
                            else:
                                lo_trabajo = lo_trabajo
                    
                                trabajo = [lt_trabajo,lo_trabajo]
                            break
                            
                        if opcion_input_co == "2":
                            # Coordenada latitud casa
                            lt_cas = input("Ingrese Coordenada de Latitud del Casa: ")

                            if len(lt_cas) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                lt_casa = float(lt_cas)
                            
                            if 2.766 <= lt_casa:
                                print("Error coordenada") 
                                exit(0)
                            elif lt_casa <= 2.548:
                                print("Error coordenada") 
                                exit(0)
                            else:
                                lt_casa = lt_casa
                                pass

                            # Coordenada longitud casa
                            lo_cas = input("Ingrese Coordenada de Longitud del Casa: ")

                            if len(lo_cas) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                lo_casa = float(lo_cas)

                            if -76.493 <= lo_casa:
                                print("Error") 
                                exit(0)
                            elif lo_casa <= -76.879:
                                print("Error") 
                                exit(0)
                            else:
                                lo_casa = lo_casa
                                    
                                casa = [lt_casa,lo_casa]   
                            break 


                        if opcion_input_co == "3":
                            # Coordenada latitud parque
                            lt_par = input("Ingrese Coordenada de Latitud del Parque: ")
                            
                            if len(lt_par) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                lt_parque = float(lt_par)

                            if 2.766 <= lt_parque:
                                print("Error") 
                                exit(0)
                            elif lt_parque <= 2.548:
                                print("Error") 
                                exit(0)
                            else:
                                lt_parque = lt_parque
                                pass
                                
                            # Coordenada longitud parque
                            lo_par = input("Ingrese Coordenada de Longitud del Parque: ")

                            if len(lo_par) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                lo_parque = float(lo_par)

                            if -76.493 <= lo_parque:
                                print("Error") 
                                exit(0)
                            elif lo_parque <= -76.879:
                                print("Error") 
                                exit(0)
                            else:
                                lo_parque = lo_parque
                                
                                parque = [lt_parque,lo_parque]
                            break

                        if opcion_input_co == "0":
                            break
                    

                    else:
                        print("Error actualización")
                        exit(0)
                
                break
                        
        if opcion_input == menu_opcion_3:
            print(f"Usted ha elegido la opción ", menu_opcion_3)
            
            # Cajibio, Cauca
            # Lat1: 2,698 Lon1: -76,680 63
            # Lat2: 2,724 Lon2: -76,693 20
            # Lat3: 2,606 Lon3: -76,742 680
            # Lat4: 2,698 Lon4: -76,690 15

            import math

            zwf =   [[2.698, -76.680, 63, 1], 
                    [2.724, -76.693, 20, 2], 
                    [2.606, -76.742, 680, 3],
                    [2.698, -76.690, 15, 4]]

            iii=iii+1

                    

            #os.system ("cls")
            
            # Validar que hay cordenadas
            
            if ii > 0:
                
                print(f"coordenada [latitud,longitud] 1 :" , "[ '", lt_trabajo, " , ", lo_trabajo, "']")
                print(f"coordenada [latitud,longitud] 2 :" , "[ '", lt_casa, " , ", lo_casa, "']")
                print(f"coordenada [latitud,longitud] 3 :" , "[ '", lt_parque, " , ", lo_parque, "']")

                trabajo = [lt_trabajo, lo_trabajo]
                casa = [lt_casa, lo_casa]
                parque = [lt_parque, lo_parque]

                lista = [trabajo, casa, parque]

                #print(f"coordenada [latitud,longitud] 1 :" , "[ '", lista[0][0], " , ", lista[0][1], "']")
                #print(f"coordenada [latitud,longitud] 2 :" , "[ '", lista[1][0], " , ", lista[1][1], "']")
                #print(f"coordenada [latitud,longitud] 3 :" , "[ '", lista[2][0], " , ", lista[2][1], "']")

            elif ii == 0:   
                print("Error sin registro de coordenadas")
                exit(0)           

            else:
                print("Error sin registro de coordenadas")
                exit(0) 

            opcion_cerca = ["1" , "2" , "3" ]            
            opcion_input_cerca = str(input(f"Por favor elija su ubicación actual (1,2 ó 3) para calcular la distancia a los puntos de conexión: "))

            while opcion_input_cerca in opcion_cerca:
                if opcion_input_cerca == "1":
                    d = []
                    zona = []
                    for k in range(4):
                        lat1 = lt_trabajo
                        lon1 = lo_trabajo
                        lat2 = zwf[k][0]
                        lon2 = zwf[k][1]
                        d = distancia(lat1, lon1, lat2, lon2)    
                        d = [d, zwf[k][2], zwf[k][0], zwf[k][1]]

                        zona.append(d)
                    zona.sort()
                    zona_new = [[zona[0][1], zona[0][0], zona[0][2], zona[0][3]], 
                                [zona[1][1], zona[1][0], zona[1][2], zona[1][3]]]
                    zona_new.sort()
                    print(zona_new)
                    print(f"La zona wifi 1: ubicada en ['",zona_new[0][2], "','",zona_new[0][3], "'] a ",int(zona_new[0][1]*1000), " metros , tiene en promedio ",zona_new[0][0], "usuarios")
                    print(f"La zona wifi 2: ubicada en ['",zona_new[1][2], "','",zona_new[1][3], "'] a ",int(zona_new[1][1]*1000), " metros , tiene en promedio ",zona_new[1][0], "usuarios") 
                        
                                
                    opcion_llegada = ["1", "2"]  
                    opcion_llegada_input = str(input(f"Elija 1 o 2 para recibir indicaciones de llegada: "))
            
                    while opcion_llegada_input in opcion_llegada:
                        if opcion_llegada_input == "1":
                            lat1 = lt_trabajo
                            lon1 = lo_trabajo
                            lat2 = zona_new[0][2]
                            lon2 = zona_new[0][3]
                            dist_zwf = int(zona_new[0][1]*1000)
                            o = ubicacion(lat1, lon1, lat2, lon2)
                            t = tiempo_pro(dist_zwf)
                            print(f"Para llegar a la zona wifi dirigirse primero al ",o[1], " y luego hacia el ", o[0])
                            print(f"-Tiempo en bus :",int(t[0]/60), " minutos")
                            print(F"-Tiempo en moto :",int(t[1]/60), " minutos")
                            salida = str(input("Presione 0 para salir "))
                            if len(casa) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                salida = float(salida)
                            break     
                                              
                            
                        if opcion_llegada_input == "2":
                            lat1 = lt_trabajo
                            lon1 = lo_trabajo
                            lat2 = zona_new[0][2]
                            lon2 = zona_new[0][3]
                            dist_zwf = int(zona_new[0][1]*1000)
                            o = ubicacion(lat1, lon1, lat2, lon2)
                            t = tiempo_pro(dist_zwf)
                            print(f"Para llegar a la zona wifi dirigirse primero al ",o[1], " y luego hacia el ", o[0])
                            print(f"-Tiempo en bus :",int(t[0]/60), " minutos")
                            print(F"-Tiempo en moto :",int(t[1]/60), " minutos")
                            salida = str(input("Presione 0 para salir "))
                            if len(casa) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                salida = float(salida)
                            break 

                    else:
                            print("Error zona wifi")
                            exit(0)
                     
                    break        
                         

                            
                if opcion_input_cerca == "2":
                    d = []
                    zona = []
                    for k in range(4):
                        lat1 = lt_casa
                        lon1 = lo_casa
                        lat2 = zwf[k][0]
                        lon2 = zwf[k][1]
                        d = distancia(lat1, lon1, lat2, lon2)    
                        d = [d, zwf[k][2], zwf[k][0], zwf[k][1]]

                        zona.append(d)
                    zona.sort()
                    zona_new = [[zona[0][1], zona[0][0], zona[0][2], zona[0][3]], 
                                [zona[1][1], zona[1][0], zona[1][2], zona[1][3]]]
                    zona_new.sort()
                    print(zona_new)
                    print(f"La zona wifi 1: ubicada en ['",zona_new[0][2], "','",zona_new[0][3], "'] a ",int(zona_new[0][1]*1000), " metros , tiene en promedio ",zona_new[0][0], "usuarios")
                    print(f"La zona wifi 2: ubicada en ['",zona_new[1][2], "','",zona_new[1][3], "'] a ",int(zona_new[1][1]*1000), " metros , tiene en promedio ",zona_new[1][0], "usuarios") 
                        
                                
                    opcion_llegada = ["1", "2"]  
                    opcion_llegada_input = str(input(f"Elija 1 o 2 para recibir indicaciones de llegada: "))
            
                    while opcion_llegada_input in opcion_llegada:
                        if opcion_llegada_input == "1":
                            lat1 = lt_casa
                            lon1 = lo_casa
                            lat2 = zona_new[0][2]
                            lon2 = zona_new[0][3]
                            dist_zwf = int(zona_new[0][1]*1000)
                            o = ubicacion(lat1, lon1, lat2, lon2)
                            t = tiempo_pro(dist_zwf)
                            print(f"Para llegar a la zona wifi dirigirse primero al ",o[1], " y luego hacia el ", o[0])
                            print(f"-Tiempo en bus :",int(t[0]/60), " minutos")
                            print(F"-Tiempo en moto :",int(t[1]/60), " minutos")
                            salida = str(input("Presione 0 para salir "))
                            if len(casa) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                salida = float(salida)
                            break 

                        if opcion_llegada_input == "2":
                            lat1 = lt_casa
                            lon1 = lo_casa
                            lat2 = zona_new[0][2]
                            lon2 = zona_new[0][3]
                            dist_zwf = int(zona_new[0][1]*1000)
                            o = ubicacion(lat1, lon1, lat2, lon2)
                            t = tiempo_pro(dist_zwf)
                            print(f"Para llegar a la zona wifi dirigirse primero al ",o[1], " y luego hacia el ", o[0])
                            print(f"-Tiempo en bus :",int(t[0]/60), " minutos")
                            print(F"-Tiempo en moto :",int(t[1]/60), " minutos")
                            salida = str(input("Presione 0 para salir "))
                            if len(casa) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                salida = float(salida)
                            break 

                    else:
                            print("Error zona wifi")
                            exit(0)
                        
                    break
                        

                if opcion_input_cerca == "3":
                    d = []
                    zona = []
                    for k in range(4):
                        lat1 = lt_parque
                        lon1 = lo_parque
                        lat2 = zwf[k][0]
                        lon2 = zwf[k][1]
                        d = distancia(lat1, lon1, lat2, lon2)    
                        d = [d, zwf[k][2], zwf[k][0], zwf[k][1]]

                        zona.append(d)
                    zona.sort()
                    zona_new = [[zona[0][1], zona[0][0], zona[0][2], zona[0][3]], 
                                [zona[1][1], zona[1][0], zona[1][2], zona[1][3]]]
                    zona_new.sort()
                    print(zona_new)
                    print(f"La zona wifi 1: ubicada en ['",zona_new[0][2], "','",zona_new[0][3], "'] a ",int(zona_new[0][1]*1000), " metros , tiene en promedio ",zona_new[0][0], "usuarios")
                    print(f"La zona wifi 2: ubicada en ['",zona_new[1][2], "','",zona_new[1][3], "'] a ",int(zona_new[1][1]*1000), " metros , tiene en promedio ",zona_new[1][0], "usuarios") 
                        
                                
                    opcion_llegada = ["1", "2"]  
                    opcion_llegada_input = str(input(f"Elija 1 o 2 para recibir indicaciones de llegada: "))
            
                    while opcion_llegada_input in opcion_llegada:
                        if opcion_llegada_input == "1":
                            lat1 = lt_parque
                            lon1 = lo_parque
                            lat2 = zona_new[0][2]
                            lon2 = zona_new[0][3]
                            dist_zwf = int(zona_new[0][1]*1000)
                            o = ubicacion(lat1, lon1, lat2, lon2)
                            t = tiempo_pro(dist_zwf)
                            print(f"Para llegar a la zona wifi dirigirse primero al ",o[1], " y luego hacia el ", o[0])
                            print(f"-Tiempo en bus :",int(t[0]/60), " minutos")
                            print(F"-Tiempo en moto :",int(t[1]/60), " minutos")
                            salida = str(input("Presione 0 para salir "))
                            if len(casa) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                salida = float(salida)
                            break 

                        if opcion_llegada_input == "2":
                            lat1 = lt_parque
                            lon1 = lo_parque
                            lat2 = zona_new[0][2]
                            lon2 = zona_new[0][3]
                            dist_zwf = int(zona_new[0][1]*1000)
                            o = ubicacion(lat1, lon1, lat2, lon2)
                            t = tiempo_pro(dist_zwf)
                            print(f"Para llegar a la zona wifi dirigirse primero al ",o[1], " y luego hacia el ", o[0])
                            print(f"-Tiempo en bus :",int(t[0]/60), " minutos")
                            print(F"-Tiempo en moto :",int(t[1]/60), " minutos")
                            salida = str(input("Presione 0 para salir "))
                            if len(casa) <= 0:
                                print("Error")
                                exit(0)
                            else:
                                salida = float(salida)
                            break 

                    else:
                            print("Error zona wifi")
                            exit(0)
                        
                    break

            else:
                    print("Error ubicación")
                    exit(0)

        

        if opcion_input == menu_opcion_4:           
            
            print(f"Usted ha elegido la opción ", menu_opcion_4)
            
            # Validar que se ingresaron coordenadas
            
            if ii > 0:
                
                trabajo = [lt_trabajo, lo_trabajo]
                casa = [lt_casa, lo_casa]
                parque = [lt_parque, lo_parque]

                lista = [trabajo, casa, parque]

                
            elif ii == 0:   
                print("Error de alistamiento")
                exit(0)           

            else:
                print("Error de alistamiento")
                exit(0) 

            # Validar que se definio ubicacion actual

            if iii > 0:
                pass

                   
            else:
                print("Error de alistamiento")
                exit(0) 
            
            
            
            informacion = {
                        "actual": [lat1, lon1],
                        "zonawifi1": [zona_new[0][2], zona_new[0][3], zona_new[0][0]],
                        "recorrido": [int(zona_new[0][1]*1000), "bus", int(t[0]/60)]
                            }
            print(informacion)
            
            
            escoger = ["0", "1"]  
            escoger_input = str(input(f"¿Está de acuerdo con la información a exportar? Presione 1 para confirmar, 0 para regresar al menú principal "))
            
            
            while escoger_input in escoger:
                if escoger_input == "1":

                    # Escribir en Archico miswifi.txt

                    archivozonawifi = open("miswifi.txt", "w")

                    archivozonawifi.write("actual" + "\n")
                    archivozonawifi.write(str(lat1) + "\n")
                    archivozonawifi.write(str(lon1) + "\n")

                    archivozonawifi.write("zonawifi1" + "\n")
                    archivozonawifi.write(str(zona_new[0][2]) + "\n")
                    archivozonawifi.write(str(zona_new[0][3]) + "\n")
                    archivozonawifi.write(str(zona_new[0][0]) + "\n")

                    archivozonawifi.write("recorrido" + "\n")
                    archivozonawifi.write(str(int(zona_new[0][1]*1000)) + "\n")
                    archivozonawifi.write("bus" + "\n")
                    archivozonawifi.write(str(int(t[0]/60)) + "\n")

                    print("Exportando archivo")
                    exit(0)

                if escoger_input == "0":
                    break
            else:
                break

        if opcion_input == menu_opcion_5:
            while True:
                print(f"Usted ha elegido la opción ", menu_opcion_5)
                # La rutina comentariada leera datos de un archivo externo con la estructura abajo presentada
                
                with open("zona_wifi.txt", "r") as f:
                    #zonas = f.readline()[0:-1].split(",")
                    zonas = f.readline()[0:-1]
                    l00 = f.readline()[0:-1]
                    l01 = f.readline()[0:-1]
                    l02 = f.readline()[0:-1]
                    l10 = f.readline()[0:-1]
                    l11 = f.readline()[0:-1]
                    l12 = f.readline()[0:-1]
                    l20 = f.readline()[0:-1]
                    l21 = f.readline()[0:-1]
                    l22 = f.readline()[0:-1]
                    l30 = f.readline()[0:-1]
                    l31 = f.readline()[0:-1]
                    l32 = f.readline()[0:-1]
                        
                    zwf =   [[l00, l01, l02, 1], 
                                [l10, l11, l12, 2], 
                                [l20, l21, l22, 3],
                                [l30, l31, l32, 4]]


            # Estrucutra Archivo zonas_wifi.txt
            # Cajibio, Cauca
            #2,698
            #-76.680
            #63
            #32.724
            #-76.693
            #20
            #2.606
            #-76.742
            #680
            #2.698
            #-76.00690
            #15
                    #Muestra para que municipio se actualizaron las coordenadas y las coordenadas actualizadas            
                    #print(f"Se han actualizado las Zonas Wifi para ", zonas)
                    #print(zwf)
                         
                fuera_input = str(input("Datos de coordenadas para zonas wifi actualizados, presione 0 para regresar al menú principal "))
                fuera = ["0"]
                if fuera_input == "0":
                        os.system ("cls") 
                        break
                else:
                        os.system ("cls") 
                        break
            
                

        if opcion_input == menu_opcion_7:
            print("Hasta pronto")
            exit(0)
            

        if opcion_input == menu_opcion_6:
            opcion_favorita = [ 1 , 2 , 3 , 4 , 5 ]
            opcion_favorita_input = int(input("Seleccione opción favorita "))

            while True:
                if opcion_favorita_input in opcion_favorita:
                                    
                    primer_digito = "4"
                    primer_digito_input = str(input("Primera adivinanza: Para confirmar por favor responda, Cuantas patas tiene un perro: ") )
                
                    if primer_digito != primer_digito_input:
                        print("Error")
                        exit(0)
                        #break
                                                        
                    else:
                        pass
                         
                    segundo_digito = "0"
                    segundo_digito_input = str(input("Segunda adivinanza: Para confirmar por favor responda, Soy lo que nadie quiere ser a la izquierda: ") )
                
                    if segundo_digito != segundo_digito_input:
                        print("Error")
                        exit(0)
                        #break                  
                
                    else:
                        pass

                    break 

               
                else:   
                    print("Error")
                    exit(0)      
                    
            
            os.system ("cls") 
            list[0], list[opcion_favorita_input-1] = list[opcion_favorita_input-1], list[0]
            list[opcion[0]], list[opcion_favorita_input-1] = list[opcion_favorita_input-1], list[opcion[0]]

            menu_opcion_1 = str(opcion[0])
            
            menu_opcion_2 = str(opcion[1])

            menu_opcion_3 = str(opcion[2])

            menu_opcion_4 = str(opcion[3])

            menu_opcion_5 = str(opcion[4])
                
    else:
        print("Error")
        intentos += 1

# Muchas gracias a Dios por haberme dado esta maravillosa oportunidad de aprender a programar
# Muchas Gracias al Profe Ferney Ayala por su guia y Orientacion
# Muchas Gracias a la PUB por esa plataforma tan bien montada

