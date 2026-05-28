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
    print("3.- Apagar microtonos")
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
    else:
        print("ERROR")