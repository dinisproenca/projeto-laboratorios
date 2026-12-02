##
# @file test_operacoes.py
# @brief Testes unitários para validar as funções do módulo operacoes.
# @author Dinis Nobre Proença, Mónica Chirindze Oliveira, Carolina Filipa Estudante Lemes, João Pedro Costa Vitorino Lima
# @version 1.0

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from operacoes import (
    contar_ocorrencias,
    diferencas_sucessivas,
    matriz_somas,
    medias_metades,
    ordenar_metades,
    valores_divisiveis,
)


class TestOperacoes(unittest.TestCase):
    ## Conjunto de testes unitários para as operações sobre vetores.

    def test_diferencas_sucessivas(self):
        self.assertEqual(diferencas_sucessivas([1, 4, 2, 10]), [3, -2, 8])

    def test_medias_metades(self):
        self.assertEqual(medias_metades([2, 4, 10, 20]), (3.0, 15.0))
        self.assertIsNone(medias_metades([5]))

    def test_contar_ocorrencias(self):
        self.assertEqual(contar_ocorrencias([1, 2, 2, 3, 2], alvo=2), 3)
        self.assertEqual(contar_ocorrencias([1, 2, 3], alvo=9), 0)

    def test_ordenar_metades(self):
        self.assertEqual(ordenar_metades([4, 1, 3, 2]), [1, 4, 3, 2])
        self.assertEqual(ordenar_metades([4, 1, 99, 2, 5]), [1, 4, 99, 5, 2])

    def test_valores_divisiveis(self):
        self.assertEqual(valores_divisiveis([-6, 5, 9, 12], 3), [-6, 9, 12])
        with self.assertRaises(ValueError):
            valores_divisiveis([1, 2, 3], 0)

    def test_matriz_somas(self):
        self.assertEqual(matriz_somas([1, 2], [10, 20]), [[11, 21], [12, 22]])


if __name__ == "__main__":
    unittest.main()
