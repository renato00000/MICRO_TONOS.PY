import winsound # libreria que permite activar sonidos
import time
print("==== simulador de microtonos ====")
maximo_microtonos = 25
microtonos_libres = 25
microtonos_activos = 0
ejecutando = True 
while ejecutando :
    print("\n=== panel de microtonos ====")
    print("1.- Ver cuantos microtonos quedan libres")
    print("2.- Activar microtonos (Activacion de sonido)")
    print("3.- Recuperar microtonos")
    print("4.- Monitorear el sonido actual")
    print("5.- Salir")
    opcion = int(input("elije una opcion (1 - 5): "))
    if opcion == 1:
        print(f"\n[INFO] tienes {microtonos_libres} microtonos disponibles para usar")
    elif opcion == 2:
        print(f"\n ACTIVAR MICROTONOS (disponibles: {microtonos_libres})")
        if microtonos_libres == 0:
            print("ya no se puede permititr mas microtonos, sonido al limite")
        else:
            try:
                cantidad = int(input("cuanto microtonos quieres activar? : "))
                if cantidad <= 0:
                    print("tienes que activar al menos 1 microtono")
                elif cantidad > microtonos_libres:
                    print(f"solo puedes activar hasta {microtonos_libres} microtonos")
                else:
                    microtonos_libres -= cantidad
                    microtonos_activos += cantidad
                    print("reproduciendo microtonos")
                   # for i in range (1, cantidad +1):
                       # print(f"microtono {i} activado....")
                       # winsound.Beep(440,440,587,880,784) # 440 hz por 300 milesimas de segundo
                        #time.sleep(0.05)
                    Frecuencias = [330,330,440,659,587,523,587,440,494,523,523,587,523,494] 
                    Duraciones = [400,400,800,800,400,400,800,800,400,400,400,400,400,800]
                    for i in range (1, cantidad +1):
                        nota_actual = Frecuencias [(i -1) % len(Frecuencias)]
                        duracion_actual = Duraciones [(i -1) % len(Duraciones)]
                        winsound.Beep(nota_actual,duracion_actual)
                        time.sleep(0.05)
            except ValueError:
                print("ERROR")
    elif opcion == 3:
        try:
            print(f"\n recuperar microtonos, actualmente hay {microtonos_activos} microtonos activos")
            cantidad = int(input("cuantos microtonos quieres recuperar? : "))
            if cantidad <= 0:
                print("Error , la cantidad de microtonos a recuperar debe ser mayor a 0")
            elif microtonos_libres + cantidad > maximo_microtonos:
                print(f"Error : no puedes apagar tantos microtonos porque el maximo es {maximo_microtonos}")
            else:
                microtonos_libres += cantidad
                microtonos_activos -= cantidad
                print(f"recuperaste {cantidad} de microtonos para ser usados en otro momento")
                winsound.Beep(440,150)
        except ValueError:
            print("Error , debes colocar un numero entero")       

    else:
        print("ERROR")