---
name: word-counter
description: Conta palavras, linhas e caracteres de um arquivo de texto e grava o resultado num JSON. Use quando pedirem estatisticas simples de um texto (quantas palavras, linhas ou caracteres).
license: MIT
---

# Word counter (v1)

Conta palavras, linhas e caracteres de um arquivo de texto UTF-8.

## Como usar

1. Rode `python3 scripts/count.py <arquivo-de-entrada> <arquivo-de-saida.json>`.
2. O JSON de saida tem `words`, `lines` e `characters`.
3. Responda com os tres numeros e o caminho do JSON gerado.

O script nao usa rede nem pacotes de fora: so a biblioteca padrao do Python.

Versão 2: a saída também traz o número de parágrafos (`paragraphs`).
