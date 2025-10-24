"""
Proyecto RPG por turnos
Este programa es un simulador de combate RPG 
(Role-Playing Game) por turnos, donde el jugador 
debe derrotar a un enemigo de su elección.
Este programa tiene como objetivo entretener 
(¡o frustrar!) al usuario, desafiándolo a pensar 
tácticamente y adaptarse a las condiciones del combate.
"""
#bibliotecas
import random
"""
Este import lo implemente para agregar el sistema de
randomizado característico de los RPG tradicionales.
Se utiliza para generar valores aleatorios en el combate:
- random.randint: Para calcular daño y curación variable.
- random.choice: Para decisiones del enemigo.
"""
import time
"""
Este import lo implemente para que el usuario vea en tiempo
el flujo del programa con time.sleep(),simulando tiempos de reacción
y mejorando la experiencia visual.
"""


def nombre_jugador():
    """
    (entrada de usuario, impresión, strings)
    Solicita al usuario su nombre y lo muestra con un 
    mensaje de bienvenida.
    Devuelve nombre en string
    """
    nombre = input("\n\n¿Cuál es tu nombre, guerrero?: ")
    time.sleep(0.5)
    print(f"\n¡Bienvenid@, {nombre}!"
           " Un enemigo viene por ti, ¿qué será?")
    return nombre


def seleccionar_enemigo():    
    """
    (entrada de usuario, condicionales, listas)
    Permite al jugador elegir la dificultad del enemigo.
    Devuelve: atributos del enemigo como tupla
    return nombre_n, hp_n, daño_min_n, daño_max_n, plus_hp_n, hp2
    """
    opcion = str(input("\nSelecciona una dificultad (1-3): "))

    if opcion == "1":
        return "Slime de naranja", 70, 3, 10, 2, 70
    elif opcion == "2":
        return "Golem de hielo", 90, 5, 20, 6, 90
    elif opcion == "3":
        return "Guardia Gigante", 150, 10, 30, 10, 150
    else:
        time.sleep(2)
        print("...aprende a leer...")
        return "La Muerte", 300, 99, 100, 10
    

def crear_enemigo(nombre_n, hp_n, daño_min_n, daño_max_n, plus_hp_n, hp2):
    """
    (listas, modularidad)
    Crea la lista de atributos del enemigo.
    Devuelve: lista del enemigo
    Formato:
    nombre_n: Nombre del enemigo
    hp_n: Vida actual del enemigo
    daño_min: Daño mínimo que puede provocar
    daño_max: Daño máximo que puede provocar
    plus_hp_n: Cantidad de HP que se puede curar
    hp2: Vida máxima (util para la inteligencia del
    enemigo para que se pueda curar cuando tenga menos
    del 50%)
    """
    return [nombre_n, hp_n, daño_min_n, daño_max_n, plus_hp_n, hp2]


def kit_jugador():    
    """
    (entrada de usuario, condicionales, listas)
    Permite al jugador elegir un kit de batalla con
    arma, HP y pociones.
    Devuelve: atributos del jugador como tupla
    """
    kit = str(input("\nElige tu arma (1-3): "))

    if kit == "1":
        print("Has elegido el Equip. 1.")
        res, daño_min, daño_max, plus_hp, stuff = 150, 6, 13, 20, 5
    elif kit == "2":
        print("Has elegido el Equip. 2.")
        res, daño_min, daño_max, plus_hp, stuff = 130, 8, 20, 20, 3
    elif kit == "3":
        print("Has elegido el Equip. 3.")
        res, daño_min, daño_max, plus_hp, stuff = 100, 9, 28, 50, 1
    else:
        print("Un gato se comió tu arma...")
        res, daño_min, daño_max, plus_hp, stuff = 100, 3, 4, 0, 0
    if kit in ["1", "2", "3"]:
        time.sleep(1)
        print("\nAhora estas equipado y listo para cualquier cosa",
              "(¿no viste un gato por ahí?).")
    else:
        time.sleep(1)
        print("¿Miau?")

    return res, daño_min, daño_max, plus_hp, stuff


def crear_jugador(nombre, res, daño_min, daño_max, plus_hp, stuff):
    """
    Crea la lista de atributos del jugador.
    Formato:
    nombre: Nombre del jugador
    hp: Vida del jugador
    daño_min: Daño mínimo que puedes provocar
    daño_max: Daño máximo que puedes provocar
    plus_hp: Cantidad de HP que se puedes curarte
    stuff: Cantidad de pociones que tienes
    """
    return [nombre, res, daño_min, daño_max, plus_hp, stuff]


def hp_combate(jugador, enemigo):
    """
    Muestra el estado actual de HP de jugador y enemigo.
    """
    time.sleep(1)
    print("\n==============================")
    print(f"꧁ {jugador[0]}: {jugador[1]} HP")
    print(f"꧂ {enemigo[0]}: {enemigo[1]} HP")
    print("==============================") 


def turno_de_jugador(jugador, enemigo):
    """
    Ejecuta el turno del jugador: atacar o curarse
    Incluye un random.randint,donde se elige un numero 
    al azar entre el daño mínimo y el daño máximo para
    determinar cuanto daño provocas.
    Tambien un contador de pociones para que no puedas
    curarte infinitamente, ¡¡asi que usa tu cabeza!!.
    Devuelve listas de jugador y enemigo actualizados
    """
    action = str(input("\nElige una acción (1-2): "))
    if action == "1":
        damage = random.randint(jugador[2], jugador[3])
        enemigo[1] -= damage
        if damage >= jugador[3]:
            time.sleep(1)
            print("\nAtacas con muchísima fuerza y"
            f"asestas un golpe CRITICO({damage} HP).".upper())
        else:
            time.sleep(1)
            print(f"\nAtacas y el enemigo pierde {damage} HP")
    elif action == "2":
        if jugador[5] > 0:
            heal = jugador[4]
            jugador[1] += heal
            jugador[5] -= 1
            time.sleep(1)
            print(f"\nRecuperaste {heal} HP. ({jugador[5]}restantes)")
        else:
            print("\nYa no tienes curaciones disponibles")
    elif action == "Krillin":
        jugador[1] -= 9999
        print("\nGOKUUUUUU AHHHH... *explota*")
    else:
        time.sleep(1)
        print("\nTe acabas de distraer")

    return jugador, enemigo


def turno_de_enemigo(enemigo, jugador): 
    """
    Ejecuta el turno del enemigo: atacar o curarse
    Incluye un sistema de randomizado donde el 
    enemigo puede decidir si curarse en un 50/50
    cuando esta a menos del 50% de su HP inicial,
    tambien cuando ataca hay un random.randint, 
    donde elige un numero entre el daño mínimo y
    el daño máximo.
    Devuelve listas de jugador y enemigo actualizados
    """
    if enemigo[1] < enemigo[5] * 0.50:
        action = random.choice(["1", "2"])
    else:
        action = "1"

    if action == "1":
        damage = random.randint(enemigo[2], enemigo[3])
        jugador[1] -= damage
        time.sleep(1)
        print(f"El enemigo te ataca y pierdes {damage} HP.")
    elif action == "2":
        heal = enemigo[4]
        enemigo[1] += heal
        time.sleep(1)
        print("El enemigo se ha regenerado vida")

    return jugador, enemigo


def combate(jugador, enemigo):
    """
    ciclo de while
    Ejecuta el ciclo de combate por turnos hasta
    que uno de los dos pierda.
    Devuelve los tubles de jugador y enemigo
    finalizadas
    """
    time.sleep(1)
    print(f"\n--¡¡Un {enemigo[0]} te bloquea el camino!!--"
          "\n--¡Comienza el combate!--")

    while jugador[1] > 0 and enemigo[1] > 0:
        hp_combate(jugador, enemigo)
        time.sleep(1)
        print(f"\n---Turno de {jugador[0]}---")
        print("1. 🗡 Atacar \n2. ⛨ Usar poción")
        jugador, enemigo = turno_de_jugador(jugador, enemigo)
        if enemigo[1] <= 0:
            break
        if jugador[1] <= 0:
            break

        hp_combate(jugador, enemigo)
        time.sleep(1)
        print("\n--- Turno del enemigo ---")
        jugador, enemigo = turno_de_enemigo(enemigo, jugador)
        if jugador[1] <= 0:
            break

    if jugador[1] <= 0:
        time.sleep(1)
        print(f"\n...Descanse en paz, {jugador[0]}...\nFin del juego\n")
    elif enemigo[1] <= 0:
        time.sleep(1)
        print(f"\n¡Has derrotado a {enemigo[0]}!:D\n")

    return jugador, enemigo


# Configuración principal
"""
Aquí es donde el codigo se vuelve funcional,
incluye que anteriormente estaban en funciones que al quitarlas
y posicionarlos correctamente, no causan un
crasheo
"""
print("\n Simulador RPG por turnos: "
      "Hecho por Juan Pablo Castillo Romero "
      "- A01715309, \nDiviertete:D")

time.sleep(2)
nombre = nombre_jugador()

time.sleep(1.5)
print("\n1. Dificultad: Fácil - Slime de naranja" 
            "\n2. Dificultad: Media - Golem de hielo" 
                "\n3. Dificultad: Difícil - Guardia Gigante")

nombre_n, hp_n, daño_min_n, daño_max_n, plus_hp_n, hp2 = seleccionar_enemigo()
enemigo = crear_enemigo(nombre_n, hp_n, daño_min_n, daño_max_n, plus_hp_n, hp2)

time.sleep(1)
print(f"\n¡¡ES UN {enemigo[0].upper()}!!"
      " No hay tiempo que perder, elige tu kit de batalla.")
time.sleep(1)
print("\n1. Armadura real (+50HP), Espada común (DMG:6-13), 5 Pociones." 
     "\n2. Protección Cuero (+30hp), Lanza común (DMG:8-20), 3 Pociones." 
        "\n3. Mazo Gigante (DMG:9-28) y una SuperPocion.")

res, daño_min, daño_max, plus_hp, stuff = kit_jugador()
jugador = crear_jugador(nombre, res, daño_min, daño_max, plus_hp, stuff)

combate(jugador, enemigo)