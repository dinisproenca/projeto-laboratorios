##
# @file operacoes.py
# @brief Operações de cálculo, pesquisa e ordenação sobre vetores inteiros.
# @author Dinis Nobre Proença, Mónica Chirindze Oliveira, Carolina Filipa Estudante Lemes, João Pedro Costa Vitorino Lima
# @version 1.0

from leitura import ler_inteiro


def diferencas_sucessivas(v: list[int]) -> list[int]:
    """!
    @brief Calcula e apresenta as diferenças entre elementos consecutivos do vetor.
    @param v Vetor de inteiros a analisar.
    @return Lista com as diferenças sucessivas (v[i] - v[i-1]).
    """
    diferencas: list[int] = []
    print("\n--- Diferencas sucessivas (v[i] - v[i-1]) ---")
    for i in range(1, len(v)):
        diff = v[i] - v[i - 1]
        diferencas.append(diff)
        print(f"Posicao {i} -> {i + 1} ({v[i]} - {v[i - 1]}): {diff}")
    return diferencas


def medias_metades(v: list[int]) -> tuple[float, float] | None:
    """!
    @brief Calcula e compara as médias da primeira e segunda metade do vetor.
    @param v Vetor de inteiros a dividir ao meio.
    @return Tuplo (media1, media2) ou None se o vetor tiver menos de 2 elementos.
    """
    tamanho = len(v)
    if tamanho < 2:
        print("\nVetor demasiado curto para dividir em duas metades.")
        return None

    meio = tamanho // 2
    soma1 = sum(v[:meio])
    soma2 = sum(v[meio:])

    media1 = soma1 / meio
    media2 = soma2 / (tamanho - meio)

    print("\n--- Media das metades ---")
    print(f"Primeira metade (indices 0..{meio - 1}): {media1:.2f}")
    print(f"Segunda metade (indices {meio}..{tamanho - 1}): {media2:.2f}")

    if media1 > media2:
        print("A primeira metade tem a maior media.")
    elif media2 > media1:
        print("A segunda metade tem a maior media.")
    else:
        print("As duas metades tem medias iguais.")

    return (media1, media2)


def contar_ocorrencias(v: list[int], alvo: int | None = None) -> int:
    """!
    @brief Conta quantas vezes um valor inteiro escolhido aparece no vetor.
    @param v Vetor de inteiros onde procurar.
    @param alvo Valor inteiro a procurar (se None, é pedido ao utilizador).
    @return Número de ocorrências de alvo no vetor.
    """
    if alvo is None:
        alvo = ler_inteiro("\nIntroduza o valor inteiro a procurar: ")
    contagem = v.count(alvo)
    print("\n--- Contagem de ocorrencias ---")
    print(f"O valor {alvo} aparece {contagem} vez(es) no vetor.")
    return contagem


def ordenar_metades(v: list[int]) -> list[int]:
    """!
    @brief Ordena a primeira metade por ordem crescente e a segunda por ordem decrescente.
    @param v Vetor de inteiros original.
    @return Novo vetor resultante da ordenação das metades.
    """
    tamanho = len(v)
    meio = tamanho // 2
    primeira_metade = sorted(v[:meio])

    if tamanho % 2 == 0:
        segunda_metade = sorted(v[meio:], reverse=True)
        resultado = primeira_metade + segunda_metade
    else:
        central = [v[meio]]
        segunda_metade = sorted(v[meio + 1 :], reverse=True)
        resultado = primeira_metade + central + segunda_metade

    print("\n--- Ordenacao das metades ---")
    print("Vetor ordenado (1.a metade crescente, 2.a decrescente):")
    print(resultado)
    return resultado


def valores_divisiveis(v: list[int], divisor: int) -> list[int]:
    """!
    @brief Filtra os elementos do vetor que são divisíveis por um inteiro não nulo.
    @param v Vetor de inteiros a analisar.
    @param divisor Divisor inteiro diferente de zero.
    @return Lista de elementos divisíveis por divisor.
    @throws ValueError Caso divisor seja igual a zero.
    """
    if divisor == 0:
        raise ValueError("O divisor nao pode ser zero.")
    return [x for x in v if x % divisor == 0]


def matriz_somas(v1: list[int], v2: list[int]) -> list[list[int]]:
    """!
    @brief Constrói uma matriz de somas a partir de dois vetores inteiros.
    @param v1 Primeiro vetor de inteiros.
    @param v2 Segundo vetor de inteiros.
    @return Matriz bidimensional onde M[i][j] = v1[i] + v2[j].
    """
    return [[a + b for b in v2] for a in v1]
