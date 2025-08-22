
def burbuja(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


def seleccion(lista):
    n = len(lista)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if lista[j] < lista[min_idx]:
                min_idx = j
        lista[i], lista[min_idx] = lista[min_idx], lista[i]
    return lista


def insercion(lista):
    for i in range(1, len(lista)):
        clave = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > clave:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = clave
    return lista


if __name__ == "__main__":

    # ---------- BURBUJA ----------
    print("\n--- Burbuja ---")
    print("Ejemplo 1:", burbuja([5, 3, 8, 4, 2]))
    print("Ejemplo 2:", burbuja([10, 9, 1, 7, 6]))
    print("Ejemplo 3:", burbuja([20, 15, 25, 5, 10]))

    # ---------- SELECCIÓN ----------
    print("\n--- Selección ---")
    print("Ejemplo 1:", seleccion([5, 3, 8, 4, 2]))
    print("Ejemplo 2:", seleccion([10, 9, 1, 7, 6]))
    print("Ejemplo 3:", seleccion([20, 15, 25, 5, 10]))

    # ---------- INSERCIÓN ----------
    print("\n--- Inserción ---")
    print("Ejemplo 1:", insercion([5, 3, 8, 4, 2]))
    print("Ejemplo 2:", insercion([10, 9, 1, 7, 6]))
    print("Ejemplo 3:", insercion([20, 15, 25, 5, 10]))
