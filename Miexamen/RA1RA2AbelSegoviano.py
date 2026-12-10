# Clases de Exception personalizadas
class HorasNovalidas(Exception):
    pass
class NoHayVehiculos(Exception):
    pass
salida = True       #Variables
plazas = 0
PLAZASMAX = 10
PRECIOHORA = 2.5    #Constantes
ESTANCIAMAX = 24

while salida:       #while para que se repita el try excepcion si sale alguna excepcion
    try:
        while salida:   #while para que inicie de nuevo el menu de opciones aun que no haya ningun fallo
            opc =int(input("\n1. Registrar entrada de vehiculo\n2. Registrar salida de vehiculo\n3. Mostrar estado del programa\n4. Finalizar programa\n"))
            if opc ==1:                                                                                              #En la opcion numero 1 comprobamos que las plazas sean menos que el maximo
                if plazas < PLAZASMAX:                                                                               #para saber si estan todas ocupadas y una vez dentro preguntamos las horas
                    while True:                                                                                      #que va a estar en vehiculo estacionado si no se permiten esaas horas fallara
                        try:                                                                                         #y tendras que escribir otra vez mas las horas.
                            horasSolicitadas = int(input("Ingrese el numero de horas estimadas de permanencia: "))   #si introduces bien las horas te dice el costo y se suman la plaza a +1 y saldria
                            if horasSolicitadas > ESTANCIAMAX or horasSolicitadas <= 0:
                                raise HorasNovalidas()
                            else:
                                precioFinal = horasSolicitadas * PRECIOHORA
                                print("El precio para", horasSolicitadas, "horas seria de:", precioFinal, "$")
                                plazas += 1
                                break
                        except HorasNovalidas:
                            print("El numero de horas esta fuera de los limites")
                else:
                    print("No hay plazas disponibles")
            elif opc==2:                                                                #En la opcion dos le dices al programa que sales y hace plazas-1 para registrar que hay una plaza libre mas
                try:
                    if plazas > 0:
                        print("La salida se a registrado correctamente")                #Si no quedan plazas no te deja sacar y te salta un error
                        plazas -= 1
                    else:
                        raise NoHayVehiculos()
                except NoHayVehiculos:
                    print("No hay vehiculos en el parking")
            elif opc==3:
                print("Numero de plazas ocupadas:",plazas)                              #Muestra datos del parking
                print("Numero de plazas libres:",PLAZASMAX-plazas)
                print("Porcentaje de ocupacion del parking:",plazas*100/PLAZASMAX,"%")
            elif opc==4:
                print("Gracias por su tiempo :)")                                       #Sale del programa
                salida=False
            else:
                print("Introduce una opcion valida")                                    #Si insertas un numero invalido te da la opcion de escribir otra vez el numero




    except ValueError:                                                                  #excepcion por defecto si un valor es erroneo(Si te piden un numero y en vez de poner "1" pones "uno")
        print("Debe introducir un valor numerico")


