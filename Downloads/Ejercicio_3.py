# Ejercicio 3: Implementar el algoritmo de ordenamiento rápido (quicksort) en Python.n
def quicksort(arr):
    # Caso base
    if len(arr) <= 1:
        return arr

    # Elegir pivote (elemento central)
    pivote = arr[len(arr) // 2]

    # Sub-arrays
    menores = [x for x in arr if x < pivote]
    iguales = [x for x in arr if x == pivote]
    mayores = [x for x in arr if x > pivote]

    # Recursividad
    return quicksort(menores) + iguales + quicksort(mayores)