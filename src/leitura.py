##
# @file leitura.py
# @brief Funções de leitura e validação de dados introduzidos pelo utilizador.
# @author Dinis Nobre Proença, Mónica Chirindze Oliveira, Carolina Filipa Estudante Lemes, João Pedro Costa Vitorino Lima
# @version 1.0

from config import MIN_VAL, MAX_VAL


def ler_inteiro(mensagem: str) -> int:
    """!
    @brief Lê um número inteiro válido a partir do teclado.
    @param mensagem Texto apresentado ao utilizador antes da leitura.
    @return O número inteiro introduzido pelo utilizador.
    """
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada invalida! Por favor introduza um numero inteiro.")


def ler_vetor(tamanho: int, nome: str) -> list[int]:
    """!
    @brief Lê um vetor de inteiros dentro do intervalo permitido.
    @param tamanho Número de elementos a ler.
    @param nome Identificação do vetor apresentada ao utilizador.
    @return Lista de inteiros validados no intervalo [MIN_VAL, MAX_VAL].
    """
    vetor: list[int] = []
    for i in range(tamanho):
        while True:
            val = ler_inteiro(
                f"Insira o {i + 1}.o valor de {nome} [{MIN_VAL}..{MAX_VAL}]: "
            )
            if val < MIN_VAL or val > MAX_VAL:
                print(
                    f"Valor fora do intervalo [{MIN_VAL}, {MAX_VAL}]! Por favor introduza novamente."
                )
            else:
                vetor.append(val)
                break
    return vetor
