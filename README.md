# JoaoGabriel_Raja_PB

Projeto de Bloco : Ciência da Computação [26E3_5]

## 1. Sobre o projeto

Este projeto tem como objetivo aplicar estruturas de dados e algoritmos
avançados na resolução de problemas computacionais, considerando
eficiência, escalabilidade, desempenho e consumo de memória.

O projeto está dividido em duas operações:

- Questão 1 — Operação Sentinela: O Sistema de Vigilância Digital.
- Questão 2 — Operação Conecta Brasil: A Expansão da Rede Nacional.

## 2. Tecnologias utilizadas

- Python 3.14.7
- SQLite
- PyCharm
- Git e GitHub
- Unittest
- Hashlib
- Argparse
- Tracemalloc
- JSON e CSV

Todos os algoritmos foram implementados utilizando Python e sua
biblioteca padrão, sem dependências externas.

## 3. Estrutura do projeto

```text
JoaoGabriel_Raja_PB/
├── questao_01/
│   ├── dados/
│   ├── resultados/
│   ├── bloom_filter.py
│   ├── repositorio.py
│   ├── sentinela.py
│   ├── relatorio.py
│   ├── main.py
│   ├── gerar_dados.py
│   ├── experimentos.py
│   ├── test_sentinela.py
│   └── relatorio_questao_01.pdf
├── questao_02/
│   ├── dados/
│   ├── resultados/
│   ├── union_find.py
│   ├── grafo.py
│   ├── kruskal.py
│   ├── conecta_brasil.py
│   ├── relatorio.py
│   ├── main.py
│   ├── gerar_dados.py
│   ├── experimentos.py
│   ├── test_conecta_brasil.py
│   └── relatorio_questao_02.pdf
├── .gitignore
└── README.md
```

## 4. Instalação e configuração

### Clonar o repositório

```bash
git clone https://github.com/joaodoreste/JoaoGabriel_Raja_PB.git
cd JoaoGabriel_Raja_PB
```

### Criar o ambiente virtual

```bash
python3 -m venv .venv
```

### Ativar o ambiente virtual

Linux ou macOS:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Não é necessária a instalação de bibliotecas externas.

---

## 5. Questão 1 — Operação Sentinela

### 5.1. Contextualização

A Operação Sentinela apresenta um problema relacionado ao processamento
de grandes volumes de consultas a identificadores suspeitos.

A consulta direta ao repositório principal pode representar um gargalo
de desempenho em sistemas que recebem grandes quantidades de requisições.

Para solucionar esse problema, foi implementado um Bloom Filter,
responsável por realizar uma verificação preliminar antes de consultar
o banco de dados definitivo.

### 5.2. Solução implementada

A solução utiliza:

- Bloom Filter implementado manualmente.
- Vetor compacto de bits utilizando bytearray.
- Funções de hash derivadas do SHA-256.
- SQLite como repositório definitivo.
- Processamento sequencial dos arquivos.
- Inserção de registros em lotes.
- Configuração da capacidade e da taxa de falsos positivos.
- Geração automática de relatórios e métricas.

O Bloom Filter classifica os identificadores em:

- DEFINITIVAMENTE_DESCONHECIDO
- POSSIVELMENTE_CONHECIDO

Somente os identificadores possivelmente conhecidos são encaminhados
para verificação definitiva no SQLite.

O Bloom Filter admite falsos positivos, mas não falsos negativos,
desde que todos os registros tenham sido carregados corretamente
e não sejam realizadas exclusões.

### 5.3. Dimensionamento do Bloom Filter

O tamanho do vetor de bits é calculado pela fórmula:

```text
m = ceil(-(n × ln(p)) / (ln(2)²))
```

A quantidade de funções de hash é calculada por:

```text
k = max(1, round((m / n) × ln(2)))
```

Onde:

- n: quantidade esperada de identificadores.
- p: probabilidade desejada de falsos positivos.
- m: quantidade de bits.
- k: quantidade de funções de hash.

### 5.4. Gerar os dados

A partir da raiz do projeto:

```bash
cd questao_01
python gerar_dados.py
```

A configuração padrão gera:

- 2.000.000 de identificadores históricos.
- 500.000 consultas.
- 50.000 consultas conhecidas.
- 450.000 consultas desconhecidas.
- Seed aleatória fixa igual a 42.

### 5.5. Executar o sistema

```bash
python main.py --capacidade 2000000 --taxa-erro 0.01
```

Para visualizar os parâmetros disponíveis:

```bash
python main.py --help
```

### 5.6. Executar os testes automatizados

```bash
python -m unittest test_sentinela -v
```

Resultado obtido:

```text
Ran 10 tests

OK
```

### 5.7. Executar os experimentos

```bash
python experimentos.py
```

Foram avaliadas três configurações:

| Configuração | Taxa desejada de falsos positivos |
|---|---:|
| A | 5% |
| B | 1% |
| C | 0,1% |

### 5.8. Resultados experimentais

| Indicador | A | B | C |
|---|---:|---:|---:|
| Registros históricos | 2.000.000 | 2.000.000 | 2.000.000 |
| Total de consultas | 500.000 | 500.000 | 500.000 |
| Consultas dispensadas | 427.264 | 445.554 | 449.566 |
| Verificações definitivas | 72.736 | 54.446 | 50.434 |
| Identificadores encontrados | 50.000 | 50.000 | 50.000 |
| Falsos positivos | 22.736 | 4.446 | 434 |
| Taxa observada de falsos positivos | 5,0524% | 0,9880% | 0,0964% |
| Consultas dispensadas (%) | 85,4528% | 89,1108% | 89,9132% |
| Quantidade de hashes | 4 | 7 | 10 |
| Memória do filtro (MiB) | 1,486594 | 2,285256 | 3,427884 |
| Tempo de carregamento (s) | 2,573022 | 3,205520 | 4,047575 |
| Tempo de consultas (s) | 0,777170 | 0,747230 | 0,766422 |

### 5.9. Análise dos resultados

Os experimentos demonstraram que o Bloom Filter reduz
significativamente a quantidade de consultas ao banco de dados.

A configuração A apresentou o menor consumo de memória,
porém registrou uma quantidade maior de falsos positivos.

A configuração B apresentou um equilíbrio entre consumo de memória
e redução de verificações definitivas.

A configuração C apresentou a menor taxa de falsos positivos,
dispensando aproximadamente 89,91% das consultas ao repositório.

Não foram observados falsos negativos nos experimentos realizados.

A taxa observada de falsos positivos foi calculada utilizando
a quantidade de consultas efetivamente desconhecidas como denominador.

### 5.10. Complexidade computacional

| Operação | Complexidade |
|---|---|
| Inserção no Bloom Filter | O(k) |
| Consulta ao Bloom Filter | O(k) |
| Espaço do Bloom Filter | O(m) bits |

Onde k representa a quantidade de hashes e m representa
a quantidade de bits do filtro.

O custo de hashing também depende do comprimento do identificador.
O armazenamento definitivo no SQLite possui custo adicional.

### 5.11. Arquivos de resultados

O `main.py` grava a execução individual em `resultados/`. O `experimentos.py` grava a comparação em `resultados_experimentos/`.

```text
questao_01/resultados/
├── consultas_resultado.txt
└── relatorio.json

questao_01/resultados_experimentos/
├── configuracao_A/
├── configuracao_B/
├── configuracao_C/
└── comparativo.csv
```

[Visualizar comparativo da Questão 1](questao_01/resultados_experimentos/comparativo.csv)

---

## 6. Questão 2 — Operação Conecta Brasil

### 6.1. Contextualização

A Operação Conecta Brasil apresenta um problema de otimização
relacionado à expansão de uma rede nacional de comunicação.

O objetivo é conectar todas as cidades possíveis utilizando
conexões de menor custo, evitando redundâncias e ciclos desnecessários.

O problema foi modelado utilizando um grafo não direcionado
e ponderado.

### 6.2. Solução implementada

A solução utiliza:

- Representação de grafos ponderados.
- Algoritmo de Kruskal implementado manualmente.
- Estrutura Union-Find implementada manualmente.
- Compressão de caminhos.
- União por tamanho.
- Identificação de componentes independentes.
- Detecção de redes desconectadas.
- Consultas de conectividade.
- Análise financeira.
- Registro das decisões do algoritmo.
- Monitoramento de tempo e memória.
- Geração automática do histórico de conexões em TXT.
- Exportação detalhada das decisões em CSV.
- Exportação dos componentes independentes em JSON.
- Apresentação das conexões selecionadas no terminal.
- Identificação explícita da viabilidade do projeto.

### 6.3. Algoritmo de Kruskal

O algoritmo de Kruskal é responsável por construir uma árvore
geradora mínima quando o grafo é conectado.

Seu funcionamento consiste em:

1. Ordenar as arestas pelo custo.
2. Identificar os componentes de cada vértice.
3. Selecionar arestas que conectam componentes diferentes.
4. Descartar conexões que formariam ciclos.
5. Unir os componentes utilizando Union-Find.
6. Finalizar quando toda a rede estiver conectada ou quando
   não existirem mais conexões disponíveis.

Caso o grafo seja desconectado, o algoritmo produz uma
floresta geradora mínima e identifica os componentes independentes.

### 6.4. Estrutura Union-Find

A estrutura Union-Find permite identificar e unir grupos
de vértices de maneira eficiente.

Foram implementadas duas otimizações:

- Compressão de caminhos.
- União por tamanho.

Essas otimizações reduzem o custo das operações de busca
e união de componentes.

### 6.5. Formato do arquivo de entrada

A primeira linha contém a quantidade de vértices e arestas.

As linhas seguintes apresentam a cidade de origem,
a cidade de destino e o custo da conexão.

Exemplo:

```text
7 11
1 2 8
1 3 5
2 3 9
2 4 11
3 4 7
3 5 12
4 5 6
4 6 10
5 6 4
5 7 13
6 7 3
```

Resultado esperado:

| Indicador | Resultado |
|---|---:|
| Cidades | 7 |
| Conexões disponíveis | 11 |
| Conexões selecionadas | 6 |
| Custo original | 88 |
| Custo mínimo | 33 |
| Economia | 55 |
| Percentual de economia | 62,5% |

### 6.6. Executar o sistema

A partir da raiz do projeto:

```bash
cd questao_02
python main.py
```

Para realizar consultas de conectividade:

```bash
python main.py --consultar 1 7 --consultar 2 5
```

Para visualizar os parâmetros disponíveis:

```bash
python main.py --help
```

A execução do sistema apresenta as conexões selecionadas,
os respectivos custos, a economia obtida e a situação
final da rede.

Exemplo de saída:

```text
Municípios analisados: 7
Conexões disponíveis: 11

Conexões selecionadas:

6 - 7 | Custo: 3
5 - 6 | Custo: 4
1 - 3 | Custo: 5
4 - 5 | Custo: 6
3 - 4 | Custo: 7
1 - 2 | Custo: 8

Total de conexões: 6
Custo total: 33

Custo de todas as conexões: 88
Economia obtida: 55
Economia percentual: 62,50%

Situação: REDE COMPLETAMENTE CONECTADA
```

Para evitar uma quantidade excessiva de informações no terminal,
são exibidas até 100 conexões selecionadas.

O histórico completo permanece disponível nos arquivos
historico.txt e decisoes.csv.


### 6.7. Gerar os dados experimentais

```bash
python gerar_dados.py
```

São gerados quatro cenários:

| Cenário | Cidades | Conexões | Tipo |
|---|---:|---:|---|
| A | 100 | 500 | Conectada |
| B | 5.000 | 25.000 | Conectada |
| C | 50.000 | 250.000 | Conectada |
| D | 100 | 500 | Desconectada |

Os dados são gerados utilizando seed fixa igual a 42,
permitindo a reprodução dos experimentos.

### 6.8. Testar uma rede desconectada

Após gerar os dados experimentais, execute:

```bash
python main.py --rede dados/rede_D.txt --resultados resultados_validacao/cenario_D --consultar 1 25 --consultar 1 100
```

Resultado esperado:

```text
Situação: PROJETO INVIÁVEL — REDE DESCONECTADA
Grupos independentes: 2
Grupos completos disponíveis em componentes.json.
O custo apresentado corresponde à floresta geradora mínima.

Cidades 1 e 25: CONECTADAS
Cidades 1 e 100: NÃO CONECTADAS
```

O sistema identifica explicitamente a impossibilidade de
conectar todos os municípios e disponibiliza os grupos
independentes no arquivo componentes.json.

Nesse cenário, não é calculada uma economia referente
à construção de uma rede nacional completa.

O diretório resultados_validacao permite realizar novos
testes sem sobrescrever as métricas experimentais originais.

### 6.9. Executar os testes automatizados

```bash
python -m unittest test_conecta_brasil -v
```

Resultado obtido:

```text
Ran 16 tests

OK
```

Os testes abrangem:

- Operações do Union-Find.
- Validação de vértices e custos.
- Redes conectadas.
- Redes desconectadas.
- Arestas duplicadas.
- Autolaços.
- Arestas com custos iguais.
- Vértices isolados.
- Registro das decisões.
- Integração e geração de relatórios.
- Geração automática do arquivo historico.txt.
- Validação do conteúdo do histórico de conexões.
- Validação dos custos registrados no histórico.
- Validação da quantidade de grupos independentes após cada união.

### 6.10. Executar os experimentos

```bash
python experimentos.py
```

### 6.11. Resultados experimentais

| Indicador | A | B | C | D |
|---|---:|---:|---:|---:|
| Cidades | 100 | 5.000 | 50.000 | 100 |
| Conexões | 500 | 25.000 | 250.000 | 500 |
| Arestas selecionadas | 99 | 4.999 | 49.999 | 98 |
| Arestas descartadas | 401 | 20.001 | 200.001 | 402 |
| Componentes | 1 | 1 | 1 | 2 |
| Rede conectada | Sim | Sim | Sim | Não |
| Custo original | 2.544.369 | 125.247.462 | 1.250.350.984 | 2.503.569 |
| Custo mínimo | 135.355 | 5.957.574 | 60.023.815 | 133.849 |
| Economia | 2.409.014 | 119.289.888 | 1.190.327.169 | N/A |
| Economia (%) | 94,68% | 95,24% | 95,20% | N/A |
| Tempo do Kruskal (s) | 0,000335 | 0,021660 | 0,313101 | 0,000307 |
| Tempo total (s) | 0,002611 | 0,112295 | 1,241384 | 0,002162 |
| Pico de memória rastreada (MiB) | 0,184262 | 6,627387 | 67,061648 | 0,183354 |

### 6.12. Análise dos resultados

Os experimentos demonstraram a capacidade do algoritmo
de Kruskal de selecionar conexões de menor custo,
preservando a conectividade quando possível.

No cenário C, o sistema processou uma rede composta por
50.000 cidades e 250.000 conexões.

O algoritmo selecionou 49.999 conexões, proporcionando
uma redução de aproximadamente 95,20% no custo original.

O tempo de execução do Kruskal foi de aproximadamente
0,313 segundo, com pico de memória rastreada de 67,06 MiB.

No cenário D, o sistema identificou corretamente dois
componentes independentes e selecionou 98 conexões.

Como não foi possível conectar todas as cidades,
o sistema não apresentou uma economia financeira
referente à construção de uma rede nacional completa.

O custo mínimo apresentado nesse cenário corresponde
à floresta geradora mínima.

### 6.13. Complexidade computacional

| Operação | Complexidade |
|---|---|
| Ordenação das arestas | O(M log M) |
| Busca no Union-Find | O(α(N)) amortizado |
| União de componentes | O(α(N)) amortizado |
| Algoritmo de Kruskal | O(N + M log(M+1)) |
| Complexidade espacial | O(N + M) |

Onde:

- N: quantidade de vértices.
- M: quantidade de arestas.
- α(N): função inversa de Ackermann.

### 6.14. Arquivos de resultados

```text
questao_02/resultados/
├── componentes.json
├── decisoes.csv
├── historico.txt
└── relatorio.json

questao_02/resultados_experimentos/
├── cenario_A/
│   ├── componentes.json
│   ├── decisoes.csv
│   ├── historico.txt
│   └── relatorio.json
├── cenario_B/
│   ├── componentes.json
│   ├── decisoes.csv
│   ├── historico.txt
│   └── relatorio.json
├── cenario_C/
│   ├── componentes.json
│   ├── decisoes.csv
│   ├── historico.txt
│   └── relatorio.json
├── cenario_D/
│   ├── componentes.json
│   ├── decisoes.csv
│   ├── historico.txt
│   └── relatorio.json
└── comparativo.csv
```

Descrição dos arquivos:

| Arquivo | Finalidade |
|---|---|
| relatorio.json | Métricas de desempenho, custos e conectividade |
| decisoes.csv | Registro detalhado das decisões do algoritmo |
| historico.txt | Histórico textual das conexões selecionadas |
| componentes.json | Identificação dos grupos de municípios conectados |
| comparativo.csv | Comparação dos quatro cenários experimentais |

O arquivo historico.txt registra cada conexão selecionada,
seu respectivo custo e a quantidade de grupos independentes
restantes após a união.

Exemplo:

```text
Conexão: 6 - 7
Custo: 3
Grupos independentes restantes: 6

Conexão: 5 - 6
Custo: 4
Grupos independentes restantes: 5
```

Os históricos foram gerados e conferidos para todos os cenários:

| Cenário | Conexões registradas |
|---|---:|
| Exemplo do enunciado | 6 |
| A | 99 |
| B | 4.999 |
| C | 49.999 |
| D | 98 |

- [Visualizar comparativo da Questão 2](questao_02/resultados_experimentos/comparativo.csv)
- [Visualizar histórico do exemplo](questao_02/resultados/historico.txt)
- [Visualizar histórico do cenário A](questao_02/resultados_experimentos/cenario_A/historico.txt)
- [Visualizar histórico do cenário B](questao_02/resultados_experimentos/cenario_B/historico.txt)
- [Visualizar histórico do cenário C](questao_02/resultados_experimentos/cenario_C/historico.txt)
- [Visualizar histórico do cenário D](questao_02/resultados_experimentos/cenario_D/historico.txt)

---

## 7. Validação geral do projeto

| Indicador | Resultado |
|---|---:|
| Questões implementadas | 2 |
| Testes da Operação Sentinela | 10 |
| Testes da Operação Conecta Brasil | 16 |
| Total de testes aprovados | 26 |
| Experimentos da Questão 1 | 3 |
| Experimentos da Questão 2 | 4 |
| Total de experimentos | 7 |

Todos os testes automatizados executados foram aprovados.

## 8. Ambiente experimental

Os experimentos foram realizados no seguinte ambiente:

- Computador: MacBook Air.
- Sistema operacional: macOS.
- Linguagem: Python 3.14.7.
- IDE: PyCharm.
- Ambiente virtual: venv.
- Controle de versão: Git.

## 9. Limitações experimentais

Os resultados apresentados correspondem a uma execução
de cada cenário, podendo variar conforme o ambiente
computacional e os recursos disponíveis.

Na Operação Sentinela, o tempo de carregamento inclui
a alimentação do Bloom Filter e do SQLite. O tempo
de consultas inclui a gravação dos resultados.

A memória apresentada na Questão 1 corresponde ao vetor
de bits do Bloom Filter, não ao processo completo.

Na Operação Conecta Brasil, a memória foi monitorada
utilizando tracemalloc, que mede alocações rastreadas
pelo Python, e não a memória residente total do processo.

A instrumentação de memória também pode influenciar
os tempos de execução.

Os custos utilizados nas redes experimentais são
sintéticos e não representam valores financeiros reais.

Os arquivos experimentais de entrada não são versionados,
pois podem ser reproduzidos pelos scripts de geração.

Na Operação Conecta Brasil, os tempos e a memória rastreada
são medidos antes da exportação dos relatórios.

A geração dos arquivos de saída não está incluída nas
métricas de desempenho apresentadas.

Os históricos textuais foram gerados posteriormente,
preservando as métricas dos experimentos originais.

## 10. Relatórios técnicos

Os relatórios técnicos apresentam a fundamentação teórica,
a implementação, a análise de complexidade, os resultados
experimentais e as conclusões de cada operação.

- [Relatório Técnico — Questão 1: Operação Sentinela](relatorios/relatorio_questao_01.pdf)
- [Relatório Técnico — Questão 2: Operação Conecta Brasil](relatorios/relatorio_questao_02.pdf)

## 11. Conclusão

O desenvolvimento deste projeto permitiu aplicar conceitos
fundamentais de estruturas de dados, algoritmos,
complexidade computacional e otimização de desempenho.

A Operação Sentinela demonstrou a eficiência de estruturas
probabilísticas na redução de consultas desnecessárias
a repositórios de dados.

A Operação Conecta Brasil demonstrou a aplicação de
algoritmos gulosos e estruturas de conjuntos disjuntos
na otimização de redes de comunicação.

Os resultados experimentais e os testes automatizados
demonstraram o funcionamento das soluções nos cenários
avaliados.


**João Gabriel Raja Gabaglia Doreste**
**Henrique Goldstein Maluhy Mendes Amaral**

Instituto Infnet

Projeto de Bloco — Ciência da Computação [26E3_5]
