import random

def crearmatriz(n):
    matriz = []
    for _ in range(n):
        fila = []
        for _ in range(n):
            fila.append(random.randint(99, 999))
        matriz.append(fila)
    return matriz

def mostrarmatriz(matriz):
    print("\nMATRIZ:")
    for fila in matriz:
        for numero in fila:
            print(f"{numero:4d}", end=" ")
        print()

def contarmultiplos(matriz, filainicial, filafinal, columnainicial, columnafinal):
    if filainicial > filafinal or columnainicial > columnafinal:
        return 0

    if filainicial == filafinal and columnainicial == columnafinal:
        numero = matriz[filainicial][columnainicial]
        if numero % 5 == 0 or numero % 7 == 0:
            return 1
        return 0

    fila_medio = (filainicial + filafinal) // 2
    columna_medio = (columnainicial + columnafinal) // 2
    return (
        contarmultiplos(matriz, filainicial, fila_medio, columnainicial, columna_medio) +
        contarmultiplos(matriz, filainicial, fila_medio, columna_medio + 1, columnafinal) +
        contarmultiplos(matriz, fila_medio + 1, filafinal, columnainicial, columna_medio) +
        contarmultiplos(matriz, fila_medio + 1, filafinal, columna_medio     + 1, columnafinal)
    )

def main():
    n = int(input("Ingrese el tamaño de la matriz (NxN): "))
    matriz = crearmatriz(n)
    mostrarmatriz(matriz)
    cantidad = contarmultiplos(matriz, 0, n - 1, 0, n - 1)
    print(f"\nCantidad de números múltiplos de 5 o 7: {cantidad}")
if __name__ == "__main__":
    main()
