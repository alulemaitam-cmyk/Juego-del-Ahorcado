import random

# Lista de palabras
palabras = ["computadora", "programacion", "ingenieria"]

# Seleccionar una palabra aleatoria
palabra = random.choice(palabras)

# Variables iniciales
letras_adivinadas = []
intentos = 6

print("BIENVENIDO AL JUEGO DEL AHORCADO")

while intentos > 0:

    progreso = ""

    for letra in palabra:
        if letra in letras_adivinadas:
            progreso += letra + " "
        else:
            progreso += "_ "

    print("\nPalabra:", progreso)
    print("Intentos restantes:", intentos)

    if all(letra in letras_adivinadas for letra in palabra):
        print("¡FELICIDADES! Has ganado.")
        break

    letra = input("Ingresa una letra: ").lower()

    if len(letra) != 1 or not letra.isalpha():
        print("Ingresa solamente una letra válida.")
        continue

    if letra in letras_adivinadas:
        print("Ya ingresaste esa letra.")
        continue

    letras_adivinadas.append(letra)

    if letra not in palabra:
        intentos -= 1
        print("La letra no pertenece a la palabra.")
    else:
        print("¡Correcto! La letra está en la palabra.")

if intentos == 0:
    print("Has perdido. La palabra era:", palabra)


