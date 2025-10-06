import random
import time


# 1️ - Função Ordenação por Seleção

def ordenacao_selecao(lista):
    n = len(lista)
    for i in range(n - 1):
        menor_indice = i
        for j in range(i + 1, n):
            if lista[j] < lista[menor_indice]:
                menor_indice = j
        if menor_indice != i:
            lista[i], lista[menor_indice] = lista[menor_indice], lista[i]
    return lista


# 2️ - Função Quicksort Recursivo

def quicksort(lista):
    if len(lista) <= 1:
        return lista
    pivo = lista[0]
    menores = [x for x in lista[1:] if x <= pivo]
    maiores = [x for x in lista[1:] if x > pivo]
    return quicksort(menores) + [pivo] + quicksort(maiores)


# 3️ - Funções de Busca


# Pesquisa Sequencial
def pesquisa_sequencial(lista, valor):
    comparacoes = 0
    for i, elem in enumerate(lista):
        comparacoes += 1
        if elem == valor:
            return i, comparacoes  # índice encontrado e número de comparações
    return -1, comparacoes  # não encontrado

# Pesquisa Binária
def pesquisa_binaria(lista, valor):
    comparacoes = 0
    inicio = 0
    fim = len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if lista[meio] == valor:
            return meio, comparacoes
        elif lista[meio] < valor:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comparacoes


# 4️ - Gerar lista de 1.000 números aleatórios

lista_original = [random.randint(1, 10000) for _ in range(1000)]

# Criar cópias para cada método de ordenação
lista_sel = lista_original.copy()
lista_quick = lista_original.copy()
lista_sorted = lista_original.copy()


# 5️ - Medir tempo de cada ordenação


# Selection Sort
inicio = time.time()
ordenacao_selecao(lista_sel)
fim = time.time()
tempo_sel = fim - inicio

# Quicksort
inicio = time.time()
lista_quick = quicksort(lista_quick)
fim = time.time()
tempo_quick = fim - inicio

# Função sorted()
inicio = time.time()
lista_sorted = sorted(lista_sorted)
fim = time.time()
tempo_sorted = fim - inicio


# 6️ - Mostrar tempos em tabela

print("\nTempo de execução de cada método de ordenação (segundos):")
print(f"{'Método':<20}{'Tempo':>10}")
print(f"{'-'*30}")
print(f"{'Selection Sort':<20}{tempo_sel:>10.5f}")
print(f"{'Quicksort':<20}{tempo_quick:>10.5f}")
print(f"{'sorted()':<20}{tempo_sorted:>10.5f}")


# 7️ - Solicitar valor ao usuário para busca

valor = int(input("\nDigite um valor para buscar na lista: "))

# Pesquisa Sequencial
indice_seq, comp_seq = pesquisa_sequencial(lista_sorted, valor)
# Pesquisa Binária (lista já está ordenada)
indice_bin, comp_bin = pesquisa_binaria(lista_sorted, valor)


# 8️ Mostrar resultados da busca

print("\nResultados da busca:")
print(f"{'Método':<20}{'Índice':>10}{'Comparações':>15}")
print(f"{'-'*45}")
print(f"{'Sequencial':<20}{indice_seq:>10}{comp_seq:>15}")
print(f"{'Binária':<20}{indice_bin:>10}{comp_bin:>15}")


# Observações:
# - Pesquisa sequencial percorre elemento por elemento → comparações podem ser altas.
# - Pesquisa binária divide a lista ao meio a cada passo → número de comparações muito menor.
# - sorted() é a função nativa do Python, muito eficiente para ordenar grandes listas.
# - Selection Sort é O(n^2), Quicksort O(n log n) em média, sorted() é otimizado em C.
