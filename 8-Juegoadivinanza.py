import random

número_secreto = random.randint(1,99)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el número secreto")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input("Introduce un número del 1 al 99: ") # Input traen un string. TODO: convertir a número:
    número = int(entrada) #Castea str a int

    if número == número_secreto:
        print("Felicitaciones, has adivinado el número secreto")
        adivinado = True  # Para que corte el bucle.
    elif número < número_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")
    
    cant_intentos += 1  # El primer intento tiene valor 0. Se van sumando intentos hasta llegar hasta el número 4 (5 intentos). En 5 ya no sigue el bucle porque no es menor a 5.

if not cant_intentos < cant_max_intentos:
    print("Game over. No has podido adivinar dentro de los 5 intentos")

# En la primera parte del código se podría usar break
# while not adivinado:
#   if not cant_intentos < cant_max_intentos:
#       print("Game over. No has podido adivinar dentro de los 5 intentos")
#       break
# Luego seguiría igual hasta cant_intentos += 1

print("El número secreto era", número_secreto)