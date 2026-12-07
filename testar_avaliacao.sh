#!/bin/sh
set -eu
cd "$(dirname "$0")"
interpretador=${PYTHON:-.venv/bin/python}
for caso in avaliacao-final-testes/q1_sentinela/*/*; do
    saida="questao_01/resultados/${caso##*/}"
    echo "Executando $caso"
    "$interpretador" questao_01/main.py --historico "$caso/historico.txt" \
        --consultas "$caso/consultas.txt" --banco ":memory:" --resultados "$saida"
done
for caso in avaliacao-final-testes/q2_conecta/*/*; do
    echo "Executando $caso"
    "$interpretador" questao_02/main.py --rede "$caso/rede.txt" \
        --resultados "questao_02/resultados/${caso##*/}"
done
