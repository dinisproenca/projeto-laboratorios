# 📊 Manipulação e Análise de Vetores Inteiros


![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Doxygen](https://img.shields.io/badge/Docs-Doxygen-2C4AA8?logo=doxygen&logoColor=white)
![Status](https://img.shields.io/badge/Estado-Concluído-brightgreen)

Trabalho prático desenvolvido no âmbito da unidade curricular de **Laboratórios de Informática** da **Licenciatura em Inteligência Artificial e Ciência de Dados** (Departamento de Informática — **Universidade da Beira Interior**).

---

## Elementos do Grupo

| Número | Nome Completo | Utilizador GitHub |
| :---: | :--- | :--- |
| **57933** | Dinis Nobre Proença | [`@dinisproenca`](https://github.com/dinisproenca) |
| **58464** | Mónica Chirindze Oliveira | [`@monica0743`](https://github.com/monica0743) |
| **58127** | Carolina Filipa Estudante Lemes | [`@carolinalemess`](https://github.com/carolinalemess) |
| **59073** | João Pedro Costa Vitorino Lima | [`@JottaPx`](https://github.com/JottaPx) |

---

## Objetivo do Projeto

O sistema consiste numa aplicação interativa em linha de comandos (CLI) desenvolvida em **Python** para a leitura, validação, análise estatística, ordenação e transformação matricial de vetores de números inteiros. 

Por configuração padrão (`config.py`), a aplicação opera sobre vetores de dimensão $N = 18$ com valores inteiros restritos ao intervalo $[-9, 23]$, garantindo validação robusta de todas as entradas introduzidas pelo utilizador.

---

## Arquitetura e Fluxo do Sistema

O projeto segue uma arquitetura modular que separa a configuração, a validação de *input*, a lógica de negócio e a apresentação visual no terminal:

```text
                        ┌──────────────────────┐
                        │     src/main.py      │
                        │ (Controlo e Ciclo)   │
                        └──────────┬───────────┘
                                   │
         ┌─────────────────────────┼─────────────────────────┐
         ▼                         ▼                         ▼
┌─────────────────┐      ┌──────────────────┐      ┌───────────────────┐
│  src/leitura.py │      │ src/operacoes.py │      │src/apresentacao.py│
│ (Input/Valid.)  │      │ (Lógica/Cálculo) │      │ (Menus e Output)  │
└────────┬────────┘      └────────┬─────────┘      └───────────────────┘
         │                        │
         └───────────┬────────────┘
                     ▼
           ┌──────────────────┐
           │  src/config.py   │
           │ (N, MIN, MAX)    │
           └──────────────────┘
```

### Fluxo de Execução

```text
[Início] ──► Leitura e validação do vetor inicial (18 inteiros em [-9, 23])
                   │
                   ▼
          ┌─────────────────┐
    ┌────►│ Menu Interativo │
    │     └────────┬────────┘
    │              ├──► [1] Diferenças sucessivas (v[i] - v[i-1])
    │              ├──► [2] Média e comparação das duas metades
    │              ├──► [3] Contagem de ocorrências de um valor
    │              ├──► [4] Ordenação (1.ª metade ↑ / 2.ª metade ↓)
    │              ├──► [5] Filtragem de valores divisíveis por d
    │              ├──► [6] Leitura de 2.º vetor e Matriz 18×18 de somas
    │              └──► [0] Terminar execução ──► [Fim]
    │                      │
    └──────────────────────┘
```

---

##  Funcionalidades Implementadas

| Opção | Funcionalidade | Módulo | Descrição Técnica |
| :---: | :--- | :--- | :--- |
| **1** | **Diferenças Sucessivas** | `operacoes.py` | Calcula e apresenta a diferença entre cada elemento e o seu antecessor ($v[i] - v[i-1]$). |
| **2** | **Média das Metades** | `operacoes.py` | Divide o vetor em duas metades, calcula as respetivas médias aritméticas e identifica a maior. |
| **3** | **Contagem de Ocorrências** | `operacoes.py` | Pesquisa um valor inteiro indicado pelo utilizador e contabiliza o número de vezes que ocorre. |
| **4** | **Ordenação das Metades** | `operacoes.py` | Atualiza o vetor ordenando a primeira metade por ordem crescente e a segunda por ordem decrescente. |
| **5** | **Valores Divisíveis por $d$** | `operacoes.py` | Filtra os elementos múltiplos de um divisor inteiro não nulo ($d \neq 0$) introduzido pelo utilizador. |
| **6** | **Matriz $18 \times 18$ de Somas** | `operacoes.py` | Lê um segundo vetor validado e constrói uma matriz $M$ onde $M_{i,j} = v1_i + v2_j$. |
| **0** | **Sair** | `main.py` | Encerra de forma limpa o ciclo principal da aplicação. |

---

## Estrutura do Repositório

```text
Projeto_LI_Grupo/
├── .gitignore                 # Ficheiros e diretorias ignorados pelo Git
├── Doxyfile                   # Configuração para geração automática da documentação
├── README.md                  # Documentação principal do repositório
├── src/                       # Código-fonte modular e páginas de documentação
│   ├── config.py              # Constantes globais (N = 18, MIN_VAL = -9, MAX_VAL = 23)
│   ├── leitura.py             # Leitura e validação de inteiros e vetores
│   ├── operacoes.py           # Algoritmos de cálculo, pesquisa, ordenação e matrizes
│   ├── apresentacao.py        # Formatação visual de menus, listas e matrizes
│   ├── main.py                # Ponto de entrada e orquestração do menu interativo
│   ├── main.md                # Página principal da documentação Doxygen
│   ├── estrutura.md           # Página auxiliar sobre a arquitetura do código
│   └── page.md                # Página auxiliar com guia de execução e testes
└── tests/                     # Testes automatizados
    └── test_operacoes.py      # Suite de testes unitários (unittest)
```

---

##  Como Executar

### Pré-requisitos
* **Python 3.10** ou superior instalado no sistema.
* **Doxygen** (opcional, apenas necessário para gerar a documentação HTML/LaTeX).

### 1. Executar a Aplicação Principal
A partir da diretoria raiz do projeto, execute:
```bash
python3 src/main.py
```

### 2. Executar os Testes Unitários
Para validar todas as funções matemáticas, de pesquisa e de tratamento de erros:
```bash
python3 -m unittest discover -s tests -v
```

### 3. Gerar a Documentação Técnica (Doxygen)
Para gerar automaticamente as páginas *Web* da documentação do código na pasta `docs/`:
```bash
doxygen
```
Após a execução, abra o ficheiro `docs/html/index.html` no seu navegador.

---

## Metodologia de Desenvolvimento

* **Controlo de Versões:** Gestão colaborativa através de **Git** e **GitHub**, com separação de responsabilidades por módulos e histórico incremental de *commits* por todos os elementos do grupo.
* **Documentação de Código:** Comentários estruturados segundo as normas do **Doxygen** (`@file`, `@brief`, `@param`, `@return`, `@throws`) em todos os ficheiros, funções e variáveis globais.
* **Qualidade e Testes:** Verificação automatizada de casos normais e casos limite (como divisores nulos e vetores de dimensão reduzida) através da biblioteca nativa `unittest`.
