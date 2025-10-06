import random
import time

def ordenacao_selecao(lista):
    n = len(lista)
    for i in range(n - 1):
        # Assume que o menor elemento é o atual
        menor_indice = i
        for j in range(i + 1, n):
            if lista[j] < lista[menor_indice]:
                menor_indice = j
        # Troca se necessário
        if menor_indice != i:
            print(f"Trocando {lista[i]} por {lista[menor_indice]}")
            lista[i], lista[menor_indice] = lista[menor_indice], lista[i]
    return lista

# Criar lista de teste
lista_teste = [random.randint(1, 1000) for _ in range(10)]
print("Lista original:", lista_teste)

# Ordenação passo a passo
lista_ordenada = ordenacao_selecao(lista_teste.copy())
print("Lista ordenada:", lista_ordenada)

# Comparação de tempo para lista grande
lista_grande = [random.randint(1, 10000) for _ in range(1000)]

# Tempo do Selection Sort
inicio = time.time()
ordenacao_selecao(lista_grande.copy())
fim = time.time()
print(f"Tempo Selection Sort: {fim - inicio:.5f} segundos")

# Tempo do sorted()
inicio_sorted = time.time()
sorted(lista_grande)
fim_sorted = time.time()
print(f"Tempo sorted(): {fim_sorted - inicio_sorted:.5f} segundos")
