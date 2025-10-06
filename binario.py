import time

# Pesquisa Sequencial
def pesquisa_sequencial(lista, valor):
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i] == valor:
            return i, comparacoes
    return -1, comparacoes


# Pesquisa Binária
def pesquisa_binaria(lista, valor):
    inicio = 0
    fim = len(lista) - 1
    comparacoes = 0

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


# Testando
lista_numerica = list(range(1, 101))  # lista de 1 até 100
valor_busca = 100

# Teste com Pesquisa Sequencial
inicio = time.time()
resultado_seq = pesquisa_sequencial(lista_numerica, valor_busca)
fim = time.time()
tempo_seq = fim - inicio

# Teste com Pesquisa Binária
inicio = time.time()
resultado_bin = pesquisa_binaria(lista_numerica, valor_busca)
fim = time.time()
tempo_bin = fim - inicio

# Resultados
print("Lista:", lista_numerica[:10], "...", lista_numerica[-10:])  # só mostrando parte
print("\n--- Pesquisa Sequencial ---")
print("Resultado:", resultado_seq)
print("Tempo:", tempo_seq)

print("\n--- Pesquisa Binária ---")
print("Resultado:", resultado_bin)
print("Tempo:", tempo_bin)
