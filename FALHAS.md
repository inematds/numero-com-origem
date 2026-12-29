# Falhas e a menor correção

| Data | O que quebrou | Menor correção | Tipo |
|---|---|---|---|
| 29/12/2026 | O pedido punha a conta ao lado do número, e o conferidor cobrava origem dos números da conta | O pedido manda salvar para o conferidor só o texto do relatório; exemplo e teste | prompt |
| 29/12/2026 | O endereço de um valor aprovava outro número igual (receita e custo de R$ 1 mil) | Coluna `frase`: o endereço só vale para a frase copiada nele | prompt |
| 29/12/2026 | `[SEM ORIGEM]`, "2026 clientes" e `12,000` passavam sem aviso | Marca vira pendência; ano só com "em", "até" ou mês; formato estrangeiro para a conferência | prompt |
