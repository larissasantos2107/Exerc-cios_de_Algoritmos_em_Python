import random
import time


# 1️ - Função recursiva Quicksort

def quicksort(lista):
    # Caso base: lista vazia ou com 1 elemento já está ordenada
    if len(lista) <= 1:
        return lista

    # Escolhemos o primeiro elemento como pivô
    pivo = lista[0]

    # Criando duas listas:
    # 'menores' = todos os elementos menores ou iguais ao pivô
    # 'maiores' = todos os elementos maiores que o pivô
    menores = [x for x in lista[1:] if x <= pivo]
    maiores = [x for x in lista[1:] if x > pivo]

    # Chama recursivamente o quicksort nas duas listas
    # e combina o resultado: menores + pivô + maiores
    return quicksort(menores) + [pivo] + quicksort(maiores)



# 2️ - Função Ordenação por Seleção (Selection Sort)

def ordenacao_selecao(lista):
    n = len(lista)
    # Percorremos cada posição da lista
    for i in range(n - 1):
        # Suponha que o menor elemento da parte não ordenada está na posição i
        menor_indice = i
        # Percorremos a parte não ordenada para encontrar o menor
        for j in range(i + 1, n):
            if lista[j] < lista[menor_indice]:
                menor_indice = j
        # Se encontrar um menor, faz a troca
        if menor_indice != i:
            lista[i], lista[menor_indice] = lista[menor_indice], lista[i]
            # imprimir a troca para ver passo a passo
            # print(f"Trocando {lista[menor_indice]} por {lista[i]}")
    return lista


# 
# 3️ - Criar listas de 10.000 elementos aleatórios
# 
lista_quick = [random.randint(1, 100000) for _ in range(10000)]
lista_selecao = lista_quick.copy()  # copia para comparar tempos


# 
# 4️ - Medir tempo do Quicksort
# 
inicio_quick = time.time()
quicksort(lista_quick)
fim_quick = time.time()
print(f"Tempo Quicksort: {fim_quick - inicio_quick:.5f} segundos")

# 
# 5️ - Medir tempo do Selection Sort
# 
inicio_sel = time.time()
ordenacao_selecao(lista_selecao)
fim_sel = time.time()
print(f"Tempo Selection Sort: {fim_sel - inicio_sel:.5f} segundos")


# 
# 6️ - Explicação direta:
# 
# - Quicksort divide e conquista: divide a lista em menores/maiores que o pivô e ordena recursivamente.
# - Selection Sort percorre toda a lista a cada passo para encontrar o menor elemento.
# - Por isso:
#   * Selection Sort: sempre O(n^2) → lento para listas grandes.
#   * Quicksort: em média O(n log n) → muito mais rápido.
