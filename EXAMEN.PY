"""Crea un programa donde:

Definas una variable numero_secreto con un valor entre 1 y 10
Pidas al usuario que adivine el número (máximo 3 intentos)
Usa un ciclo while para los intentos
Indica si el número es mayor o menor que el intento
Muestra si ganó o perdió al final

Si el usuario agota los intentos sal del programa C"""




numero_secreto = 7   
intentos = 3       

print("¡Adivina el número secreto entre 1 y 10!")
print("Tienes 3 intentos.\n")

while intentos > 0:
    intento = int(input("Ingresa tu número: "))

    if intento == numero_secreto:
        print(" ¡Felicidades! Adivinaste el número.")
        break
    else:
        intentos -= 1
        if intento < numero_secreto:
            print("El número secreto es MAYOR.")
        else:
            print("El número secreto es MENOR.")
        
        print(f"Te quedan {intentos} intentos.\n")

if intentos == 0:
    print(" Has agotado todos los intentos.")
    print(f"El número secreto era: {numero_secreto}")
