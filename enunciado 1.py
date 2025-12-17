#calculamos los numeros pares e impares

pares = 0
impares = 0

while True:
    entrada = input("Ingresa un número (o fin parar dar por terminado el algoritmo; ")

    if entrada.lower() == "fin":
        break

    try:
        num = int(entrada)
        if num == 0:
            continue  # no se cuenta el cero

        if num % 2 == 0:
            pares += 1
        else:
            impares += 1

    except ValueError:
        print("Entrada inválida, escribe un número o 'fin'.")

print("Cantidad de pares:", pares)
print("Cantidad de impares:", impares)














