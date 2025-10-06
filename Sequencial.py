# Função de Pesquisa Sequencial 
def pesquisa_sequencial(lista, valor):
    
    """
    Percorre a lista procurando o valor.
    Retorna o índice se encontrar, ou -1 caso contrário.
    """
    for i in range(len(lista)):
        if lista[i] == valor:
            return i  # valor encontrado
    return -1  # valor não encontrado


# Função de Pesquisa Sequencial com contagem de comparações
def pesquisa_sequencial_contagem(lista, valor):
    """
    Percorre a lista procurando o valor.
    Retorna uma tupla (índice, comparações).
    Se não encontrar, retorna (-1, comparações).
    """
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1  # cada comparação feita
        if lista[i] == valor:
            return i, comparacoes  # valor encontrado
    return -1, comparacoes  # valor não encontrado



# Testando as funções

lista_numerica = [15, 8, 23, 7, 42, 3, 19, 31, 5, 12]

print("Lista:", lista_numerica)

# Testando pesquisa simples
print("\n--- Pesquisa Simples ---")
print("Buscando 42:", pesquisa_sequencial(lista_numerica, 42))
print("Buscando 100:", pesquisa_sequencial(lista_numerica, 100))

# Testando pesquisa com contagem
print("\n--- Pesquisa com Contagem ---")
print("Buscando 42:", pesquisa_sequencial_contagem(lista_numerica, 42))
print("Buscando 100:", pesquisa_sequencial_contagem(lista_numerica, 100))
