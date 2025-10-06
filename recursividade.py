# 1️ - Função recursiva fatorial
def fatorial(n):
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n - 1)

# Testes fatorial
print("Fatorial:")
for i in range(7):
    print(f"{i}! = {fatorial(i)}")

# 2️ - Função recursiva Fibonacci
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# Testes Fibonacci
print("\nFibonacci:")
testes_fib = [0, 1, 5, 10]
for n in testes_fib:
    print(f"Fibonacci({n}) = {fibonacci(n)}")

# 3️ - Função recursiva soma acumulada
def soma_acumulada(n):
    if n == 1:
        return 1
    return n + soma_acumulada(n - 1)

# Teste soma acumulada
n = 10
print(f"\nSoma acumulada até {n}: {soma_acumulada(n)}")
