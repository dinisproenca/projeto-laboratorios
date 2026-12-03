[main.md](https://github.com/user-attachments/files/35838193/main.md)
@mainpage Projeto de Laboratórios de Informática

Documentação técnica gerada automaticamente via **Doxygen** para o projeto da unidade curricular de **Laboratórios de Informática** (Licenciatura em Inteligência Artificial e Ciência de Dados — Universidade da Beira Interior).

## Elementos do Grupo

- **57933** — Dinis Nobre Proença (`dinisproenca`)
- **58464** — Mónica Chirindze Oliveira (`monica0743`)
- **58127** — Carolina Filipa Estudante Lemes (`carolinalemess`)
- **59073** — João Pedro Costa Vitorino Lima (`JottaPx`)

## Como Executar

A partir da diretoria raiz do projeto, utilize os seguintes comandos no terminal:

- **Executar a aplicação principal:**
  ```bash
  python3 src/main.py
  ```
- **Executar os testes unitários:**
  ```bash
  python3 -m unittest discover -s tests
  ```

## Resumo das Funcionalidades (Menu)

Após a leitura inicial de um vetor de 18 inteiros no intervalo $[-9, 23]$, a aplicação disponibiliza as seguintes opções:

- **1 — Diferenças sucessivas:** calcula e apresenta a diferença entre cada elemento e o anterior ($v[i] - v[i-1]$).
- **2 — Média das metades:** calcula a média aritmética da primeira e da segunda metade do vetor e indica qual é superior.
- **3 — Contagem de ocorrências:** contabiliza quantas vezes um valor inteiro escolhido pelo utilizador surge no vetor.
- **4 — Ordenação das metades:** ordena a primeira metade por ordem crescente e a segunda metade por ordem decrescente.
- **5 — Valores divisíveis por $d$:** filtra os elementos do vetor que são múltiplos de um divisor inteiro não nulo ($d \neq 0$).
- **6 — Matriz $18 \times 18$ de somas:** lê um segundo vetor e constrói a matriz resultante da soma par a par dos dois vetores.
- **0 — Sair:** encerra o programa.

## Navegação

- @ref arquitetura
- @ref guia_utilizacao
