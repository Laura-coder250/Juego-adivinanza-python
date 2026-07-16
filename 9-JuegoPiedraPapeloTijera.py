nombre1 = input("¿Cómo se llama el Jugador 1?: ")
nombre2 = input("¿Cómo se llama el Jugador 2?: ")

# A diferencia de Print, Input admite un solo argumento. f-string (formatted string) permite insertar variables o expresiones dentro de un texto, con llaves.
# strip y lower permiten que el valor ingresado a los jugadores sea comparable con "piedra", "papel" y "tijera", en minúsculas y sin espacios.

cant_juegos = 0
cant_max_juegos = 3

while cant_juegos < cant_max_juegos:
    jugador1 = input(f"Hola {nombre1}. ¿Qué elegís: piedra, papel o tijera?: ").strip().lower()
    jugador2 = input(f"Hola {nombre2}. ¿Qué elegís: piedra, papel o tijera?: ").strip().lower()


    condicion1 = jugador1 == "piedra" and jugador2 == "tijera"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijera" and jugador2 == "papel"


    if jugador1 == jugador2:
        print("¡Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("¡Ha ganado", nombre1,"!")
    else:
        print("¡Ha ganado", nombre2,"!")
    
    cant_juegos += 1

print("GAME OVER")