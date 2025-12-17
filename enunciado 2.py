# promedios de las temperaturas 1 y 2

suma_T1 = 0
suma_T2 = 0

for i in range(1, 11):
    print(f" Par de temperaturas {i}")
    T1 = float(input("Ingresa T1: "))
    T2 = float(input("Ingresa T2: "))

    suma_T1 += T1
    suma_T2 += T2

promedio_T1 = suma_T1 / 10
promedio_T2 = suma_T2 / 10

print("\nRESULTADOS:")
print("Promedio de T1:", promedio_T1)
print("Promedio de T2:", promedio_T2)




















