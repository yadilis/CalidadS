import time 

def factorial_iterativo(n):
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i  
    return resultado

def factorial_recursivo(n):
    if n == 0 or n ==1:
        return 1
    return n * factorial_recursivo(n -1)

n = 20
print(f"-------- Calculando el factorial de {n} de forma iterativa --------")
inicio = time.time()
resultado = factorial_iterativo(n)
fin = time.time()

print(f"El factorial de {n} es {resultado}")
print(f"Tiempo de ejecución: {fin - inicio} segundos")


print(f"-------- Calculando el factorial de {n} de forma recursiva --------")
inicio = time.time()
resultado = factorial_recursivo(n)
fin = time.time()

print(f"El factorial de {n} es {resultado}")
print(f"Tiempo de ejecución: {fin - inicio} segundos")
