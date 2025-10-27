import random

numero_secreto = random.randint(0, 100)
adivinado = False

print("Bienvenido al juego de adivinar numero secreto")

while not adivinado:
    numero = int(input("Introduce un numero del 1 al 99: "))

    if numero == numero_secreto:
        print("Felicitaciones adivinaste el numero secreto")
        adivinado = True
    elif numero < numero_secreto:
        print ("El numero es mayor al ingresado")
    else:
        print ("El numero es menor al ingresado")