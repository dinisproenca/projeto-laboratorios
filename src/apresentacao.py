##
# @file apresentacao.py
# @brief Funções de apresentação visual e menus interativos no terminal.
# @author Dinis Nobre Proença, Mónica Chirindze Oliveira, Carolina Filipa Estudante Lemes, João Pedro Costa Vitorino Lima
# @version 1.0


def mostrar_menu() -> None:
    """!
    @brief Apresenta no ecrã o menu de opções disponíveis.
    """
    print("\n================ MENU ================")
    print("1 - Diferencas sucessivas entre elementos consecutivos")
    print("2 - Media de cada metade do vetor")
    print("3 - Contagem de ocorrencias de um valor")
    print("4 - Ordenacao das metades (crescente / decrescente)")
    print("5 - Valores divisiveis por d")
    print("6 - Segundo vetor e matriz 18x18 de somas")
    print("0 - Sair")
    print("======================================")


def apresentar_lista(titulo: str, dados: list[int]) -> None:
    """!
    @brief Apresenta uma lista de inteiros acompanhada de um título.
    @param titulo Cabeçalho descritivo da listagem.
    @param dados Lista de valores inteiros a exibir.
    """
    print(f"\n--- {titulo} ---")
    print(dados)


def apresentar_matriz(titulo: str, matriz: list[list[int]]) -> None:
    """!
    @brief Apresenta no terminal uma matriz bidimensional formatada.
    @param titulo Cabeçalho descritivo da matriz.
    @param matriz Matriz de inteiros a exibir.
    """
    print(f"\n--- {titulo} ---")
    for linha in matriz:
        print(" ".join(f"{val:4d}" for val in linha))
