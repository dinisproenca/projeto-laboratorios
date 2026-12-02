##
# @file main.py
# @brief Ponto de entrada principal do programa e gestão do ciclo de interação.
# @author Dinis Nobre Proença, Mónica Chirindze Oliveira, Carolina Filipa Estudante Lemes, João Pedro Costa Vitorino Lima
# @version 1.0

from apresentacao import apresentar_lista, apresentar_matriz, mostrar_menu
from config import N
from leitura import ler_inteiro, ler_vetor
from operacoes import (
    contar_ocorrencias,
    diferencas_sucessivas,
    matriz_somas,
    medias_metades,
    ordenar_metades,
    valores_divisiveis,
)


def main() -> None:
    """!
    @brief Função principal que gere a leitura inicial e o ciclo do menu.
    """
    vetor = ler_vetor(N, "vetor inicial")

    while True:
        mostrar_menu()
        try:
            opcao = int(input("Escolha uma opcao: "))
        except ValueError:
            print("Opção invalida! Por favor introduza um numero.")
            continue

        if opcao == 1:
            diferencas_sucessivas(vetor)
        elif opcao == 2:
            medias_metades(vetor)
        elif opcao == 3:
            contar_ocorrencias(vetor)
        elif opcao == 4:
            vetor = ordenar_metades(vetor)
        elif opcao == 5:
            divisor = ler_inteiro("\nIntroduza o divisor inteiro d (d != 0): ")
            if divisor == 0:
                print("O divisor nao pode ser zero!")
            else:
                divisiveis = valores_divisiveis(vetor, divisor)
                apresentar_lista(f"Valores divisiveis por {divisor}", divisiveis)
        elif opcao == 6:
            segundo_vetor = ler_vetor(N, "segundo vetor")
            matriz = matriz_somas(vetor, segundo_vetor)
            apresentar_matriz(f"Matriz {N}x{N} de somas", matriz)
        elif opcao == 0:
            print("\nA sair do programa...")
            break
        else:
            print("\nOpcao desconhecida! Escolha entre 0 e 6.")


if __name__ == "__main__":
    main()
