# Relatório Técnico

**Autor:** Nadson de Santana Sousa

**Professor:** Antonio Lopes Apolinario Junior

## Interpretação da problemática
A base do protótipo consiste em um protocolo composto por três campos: **2 campos** de números inteiros e **1 campo** alfabético. Esses campos separados por traços.
A organização se baseia na ordenação que vai além da sequência cronológica e por tipo de atendimento, sendo necessária uma **ordenação lexicográfica**.

## Escolha do algoritmo de ordenação
Com base nisso, o algoritmo de ordenação escolhido foi o **Radix Sort**, um algoritmo não comparativo (diferente dos algoritmos Selection Sort, Insertion Sort e Bubble Sort).
O **Radix Sort** apresenta uma ordenação por contagem, utilizando o **Couting Sort** como auxiliador de processamento paralelo, o que o torna ideal para **ordenação lexicográfica**, uma vez que o **Radix Sort (LSD)** é projetado para ordenar chaves de tamanho fixo, como strings. O que o torna um algoritmo consideravelmente eficiente, com uma complexidade de $O(N \cdot L)$

### Funcionamento
O Radix Sort, com o Least Significant Digit (LSD) itera pelos caracteres da chave da direita para a esquerda. A cada iteração, ele chama o Counting Sort como processamento paralelo de ordenação. O Counting Sort executa essa tarefa sem modificar o vetor original ao criar dois Vetores (TADs) auxiliares. Com isso, a ordenação final é construída.

## Protótipo
O protótipo se baseia na Modularização e Tipos Abstratos de Dados (TADs) para garantir a legibilidade, manutenção e escalabilidade dos códigos.

### Módulos:
* **`main.py`:** Faz a execução do programa.
* **`Vetor.py`:** Responsável pela criação do TAD `Vetor`, estrutura fundamental que substitui a lista do Python.
* **`Tupla.py`:** Responsável pela criação do TAD `ParChaveValor`, que simula uma tupla e serve como auxílio para agrupar as chaves e valores na ordenação.
* **`Arquivo.py`:** Faz toda a gerência com o sistema de arquivos (leitura e escrita), operando sobre o TAD `Vetor`.
* **`Ordena.py`:** Responsável pelos algoritmos de ordenação (`radixSort` e `countingSort`), implementados para operar sobre o TAD `Vetor`.

---


## Referências

* [UNICRUZ (2017). **Método de Ordenação de Dados RadixSort** (PDF).](https://home.unicruz.edu.br/seminario/anais/anais-2017/XXII%20SEMIN%C3%81RIO%20INTERINSTITUCIONAL%202017%20-%20ANAIS/GRADUA%C3%87%C3%83O%20-%20TRABALHOS%20COMPLETOS_CI%C3%8ANCIAS%20EXATAS,%20AGR%C3%81RIAS%20E%20ENGENHARIAS/M%C3%89TODO%20DE%20ORDENA%C3%87%C3%83O%20DE%20DADOS%20RADIXSORT.pdf)
* [USP (2020). **Aula 11: Ordenação em Tempo Linear, Radix Sort** (PDF).](https://www.each.usp.br/digiampietri/SIN5013/11-tempoLinear_RadixSort.pdf)
* [GitHub Pages (João Arthur). **Ordenação em Tempo Linear: Radix, Counting e Bucket Sort**.](https://joaoarthurbm.github.io/eda/posts/ordenacao-linear/)