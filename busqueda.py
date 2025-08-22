
def busqueda_lineal(lista, objetivo):
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1


def busqueda_binaria_iterativa(lista, objetivo):
    izquierda, derecha = 0, len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

def busqueda_binaria_recursiva(lista, objetivo, izquierda=0, derecha=None):
    if derecha is None:
        derecha = len(lista) - 1
    if izquierda > derecha:
        return -1
    medio = (izquierda + derecha) // 2
    if lista[medio] == objetivo:
        return medio
    elif lista[medio] < objetivo:
        return busqueda_binaria_recursiva(lista, objetivo, medio + 1, derecha)
    else:
        return busqueda_binaria_recursiva(lista, objetivo, izquierda, medio - 1)


if __name__ == "__main__":

    # ---------- LINEAL ----------
    lista_lineal = ["manzana", "banana", "cereza", "kiwi", "naranja"]
    print("\n--- Búsqueda Lineal (Iterativa) ---")
    print("Ejemplo 1: Buscar 'cereza' → posición", busqueda_lineal(lista_lineal, "cereza"))
    print("Ejemplo 2: Buscar 'kiwi' → posición", busqueda_lineal(lista_lineal, "kiwi"))
    print("Ejemplo 3: Buscar 'pera' →", busqueda_lineal(lista_lineal, "pera"))  # no existe

    # ---------- BINARIA ITERATIVA ----------
    lista_binaria = ["ana", "carlos", "jose", "maria", "pedro"]
    print("\n--- Búsqueda Binaria Iterativa ---")
    print("Ejemplo 1: Buscar 'jose' → posición", busqueda_binaria_iterativa(lista_binaria, "jose"))
    print("Ejemplo 2: Buscar 'ana' → posición", busqueda_binaria_iterativa(lista_binaria, "ana"))
    print("Ejemplo 3: Buscar 'lucia' →", busqueda_binaria_iterativa(lista_binaria, "lucia"))  # no existe

    # ---------- BINARIA RECURSIVA ----------
    print("\n--- Búsqueda Binaria Recursiva ---")
    print("Ejemplo 1: Buscar 'jose' → posición", busqueda_binaria_recursiva(lista_binaria, "jose"))
    print("Ejemplo 2: Buscar 'ana' → posición", busqueda_binaria_recursiva(lista_binaria, "ana"))
    print("Ejemplo 3: Buscar 'lucia' →", busqueda_binaria_recursiva(lista_binaria, "lucia"))  # no existe
