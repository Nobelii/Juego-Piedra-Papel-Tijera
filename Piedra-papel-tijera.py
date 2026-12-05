# Piedra, Papel o Tijera
# Version basica, todavia no esta terminado

import random

# marcadores en 0
jugador = 0
pc = 0
empates = 0

opcion = -1  # empieza en -1 para que entre al while

# el juego se repite hasta que el usuario escriba 0
while opcion != 0:
    print("1 piedra, 2 papel, 3 tijera, 0 salir")
    opcion = int(input("Elige una opcion: "))

    # si escribe 0 se muestra el marcador final
    if opcion == 0:
        print("Marcador final")
        print("Jugador:", jugador, "PC:", pc, "Empates:", empates)

    # si escribe algo que no es 1, 2 o 3 sale error
    elif opcion != 1 and opcion != 2 and opcion != 3:
        print("Error: opcion no valida")

    # si la opcion es valida juega la PC
    else:
        pc_elige = random.randint(1, 3)  # la PC elige un numero al azar

        # mostrar la jugada de cada uno
        print("Tu elegiste:", opcion)
        print("La PC eligio:", pc_elige)

        # comparar las jugadas
        if opcion == pc_elige:
            print("Empate")
            empates = empates + 1
        elif opcion == 1 and pc_elige == 3:
            print("Ganaste")
            jugador = jugador + 1
        elif opcion == 2 and pc_elige == 1:
            print("Ganaste")
            jugador = jugador + 1
        elif opcion == 3 and pc_elige == 2:
            print("Ganaste")
            jugador = jugador + 1
        else:
            print("Perdiste")
            pc = pc + 1

        # mostrar marcador actual
        print("Jugador:", jugador, "PC:", pc, "Empates:", empates)

# falta:
# - que no se rompa si escriben letras
# - mostrar piedra/papel/tijera en vez del numero
# - preguntar si quiere jugar otra vez