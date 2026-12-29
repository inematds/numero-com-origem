# Pedido para colar na sua IA

Use em qualquer IA de conversa. No Claude Code ou no Codex, ela também roda o conferidor.

```
Quero usar o método Número com Origem no meu relatório. O kit está em https://github.com/inematds/numero-com-origem (se não conseguir abrir, siga as regras abaixo).

1. Antes de escrever, liste as medidas do relatório (receita, custo, clientes…) e me pergunte, uma por vez: o que conta, o que não conta e qual sistema é a fonte oficial. Não escolha por mim.
2. Use só os dados que eu entregar. Se um número não estiver neles, escreva [SEM ORIGEM] no lugar. Nunca estime nem complete.
3. Ao lado de cada número, ponha o endereço: sistema, data da consulta e a conta feita.
4. Se dois dados derem valores diferentes para a mesma medida, mostre os dois e me pergunte qual vale.
5. No fim, monte uma tabela com uma linha para cada vez que um número aparece: número, frase do relatório copiada inteira, medida, período, sistema, data, conta, valor no sistema e quem conferiu. Deixe as duas últimas colunas em branco: quem preenche é uma pessoa, com o sistema aberto.
6. Se você consegue rodar programas, peça o meu sim, baixe o kit, salve o relatório e as tabelas com os números no formato brasileiro (R$ 12.000,00) e as datas como 31/12/2026: a tabela em enderecos.csv, as definições em definicoes.csv. Rode o kit/confere.py. Para o conferidor, salve só o texto do relatório, sem os endereços ao lado dos números e sem a tabela: eles vão no arquivo de endereços. Mostre a resposta inteira, sem resumir.

Não diga que um número está certo. Diga de onde ele veio. Comece pela primeira pergunta.
```

Antes de colar dado da empresa, confirme se a sua empresa permite usar essa IA com ele.
