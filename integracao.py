import random


# 1️ - Função recursiva para soma acumulada de uma lista

def soma_acumulada_lista(lista):
    # Caso base: lista vazia
    if not lista:
        return 0
    # Retorna o primeiro elemento + soma do restante da lista
    return lista[0] + soma_acumulada_lista(lista[1:])


# 2️ - Função recursiva Quicksort

def quicksort(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[0]
    menores = [x for x in lista[1:] if x <= pivo]
    maiores = [x for x in lista[1:] if x > pivo]
    return quicksort(menores) + [pivo] + quicksort(maiores)


# 3️ - Função recursiva de pesquisa binária

def pesquisa_binaria_rec(lista, valor, inicio=0, fim=None, comparacoes=[0]):
    if fim is None:
        fim = len(lista) - 1
    if inicio > fim:
        return -1, comparacoes[0]  # não encontrado
    meio = (inicio + fim) // 2
    comparacoes[0] += 1
    if lista[meio] == valor:
        return meio, comparacoes[0]
    elif lista[meio] < valor:
        return pesquisa_binaria_rec(lista, valor, meio + 1, fim, comparacoes)
    else:
        return pesquisa_binaria_rec(lista, valor, inicio, meio - 1, comparacoes)


# 4️ - Função recursiva fatorial

def fatorial(n):
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n - 1)


# 5️ - Função recursiva Fibonacci

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# 6️ - Gerar lista com 20 números aleatórios

lista = [random.randint(1, 200) for _ in range(20)]
print("Lista original:", lista)


# 7️ - Ordenar a lista com Quicksort

lista_ordenada = quicksort(lista)
print("Lista ordenada:", lista_ordenada)


# 8️ - Somar todos os elementos da lista recursivamente

soma_total = soma_acumulada_lista(lista_ordenada)
print("Soma acumulada dos elementos:", soma_total)


# 9️ - Pesquisa binária recursiva para verificar se 100 está presente

indice_100, comparacoes = pesquisa_binaria_rec(lista_ordenada, 100)
if indice_100 != -1:
    print(f"Valor 100 encontrado na posição {indice_100} com {comparacoes} comparações")
else:
    print(f"Valor 100 não encontrado após {comparacoes} comparações")


# 10 - Calcular fatorial do maior número

maior = max(lista_ordenada)
fatorial_maior = fatorial(maior)
print(f"Fatorial do maior número ({maior}): {fatorial_maior}")


# 11 - Calcular Fibonacci do tamanho da lista

fib_n = fibonacci(len(lista_ordenada))
print(f"{len(lista_ordenada)}-ésimo número de Fibonacci: {fib_n}")


# 12 - Análise de Complexidade

"""
Complexidade das funções:

1. soma_acumulada_lista: O(n) → percorre cada elemento da lista uma vez.
2. quicksort: O(n log n) em média, O(n^2) no pior caso (lista já ordenada ou pivô ruim).
3. pesquisa_binaria_rec: O(log n) → divide a lista pela metade a cada chamada.
4. fatorial: O(n) → n chamadas recursivas.
5. fibonacci (recursivo simples): O(2^n) → cresce exponencialmente, ineficiente para n grande.

Observações:
- Para listas pequenas (20 elementos), o Fibonacci recursivo funciona, mas não é recomendado para valores grandes.
- Quicksort é eficiente para ordenar antes da pesquisa binária.
- A soma recursiva é simples e linear.
"""
