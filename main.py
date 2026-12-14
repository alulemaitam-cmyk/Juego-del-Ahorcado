from funciones import menu, seleccionar_palabra, mostrar_palabra

from funciones import verificar_letra, ha_ganado, mostrar_resultado

# Lista de palabras
palabras = ["computadora", "programacion", "ingenieria"]

while True:
    opcion = menu()

    if opcion == "1":
        # Cada partida empieza con valores nuevos
        palabra = seleccionar_palabra(palabras)
        letras_adivinadas = []
        intentos = 6

        while intentos > 0:
            print("\nPalabra:", mostrar_palabra(palabra, letras_adivinadas))
            print("Intentos restantes:", intentos)

            if ha_ganado(palabra, letras_adivinadas):
                break

            letra = input("Ingresa una letra (sin tildes): ").lower()

            if len(letra) != 1 or not letra.isalpha():
                print("Ingresa solamente una letra válida.")
                continue

            if letra in letras_adivinadas:
                print("Ya ingresaste esa letra.")
                continue

            letras_adivinadas.append(letra)

            if verificar_letra(letra, palabra):
                print("¡Correcto! La letra está en la palabra.")
            else:
                intentos -= 1
                print("La letra no pertenece a la palabra.")

        mostrar_resultado(intentos, palabra)

    elif opcion == "2":
        print("¡Hasta luego!")
        break

    else:
        print("Opción no válida.")



