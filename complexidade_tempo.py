import time

# Explicação das complexidades

# Pesquisa Sequencial:
#    Basicamente vai olhando cada item da lista até achar ou acabar.
#    Se tiver logo no começo é rapidinho (O(1)),
#    mas se tiver no final ou nem existir, tem que olhar tudo (O(n)).

# Pesquisa Binária:
#    Funciona só em listas ordenadas.
#    A ideia é dividir a lista no meio várias vezes,
#    descartando metade dela a cada passo.
#    Isso faz com que seja MUITO mais rápida (O(log n)).
#    Se der sorte de achar logo de cara no meio → O(1).

# Ordenação por Seleção (Selection Sort):
#    A cada passo pega o menor valor e coloca na frente.
#    Mesmo se a lista já tiver ordenada, ele vai comparar do mesmo jeito.
#    Então no geral é O(n²), bem pesadinho pra listas grandes.



# Implementação das buscas


# Pesquisa Sequencial
def pesquisa_sequencial(lista, valor):
    for i in range(len(lista)):
        if lista[i] == valor:
            return i
    return -1


# Pesquisa Binária
def pesquisa_binaria(lista, valor):
    inicio = 0
    fim = len(lista) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == valor:
            return meio
        elif lista[meio] < valor:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1



# Teste com listas grandes

tamanhos = [10_000, 100_000, 1_000_000]
valor = -1  # pior caso: valor não existe

for n in tamanhos:
    lista = list(range(1, n + 1))

    print(f"\n🔹 Lista com {n} elementos")

    # Pesquisa Sequencial
    inicio = time.time()
    pesquisa_sequencial(lista, valor)
    fim = time.time()
    print(f"Tempo Sequencial: {fim - inicio:.6f} segundos")

    # Pesquisa Binária
    inicio = time.time()
    pesquisa_binaria(lista, valor)
    fim = time.time()
    print(f"Tempo Binária: {fim - inicio:.6f} segundos")
