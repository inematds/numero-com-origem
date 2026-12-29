# Número com Origem

[![Número com Origem](guia/assets/banner.jpg)](https://inematds.github.io/numero-com-origem/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

A IA fez o seu relatório e alguém vai perguntar de onde veio um número. O Número com Origem é um kit grátis para quem apresenta, aprova ou assina relatório. Ele faz a IA perguntar o que cada medida significa, guarda o endereço de cada valor (sistema, data e conta) e aponta os números que ninguém sabe explicar. Você precisa da IA que já usa e de acesso ao sistema de onde os dados saem.

## 📖 Guia de uso

Guia completo, com as 3 perguntas e exemplos: **https://inematds.github.io/numero-com-origem/guia/**

🎬 Vídeo: [A IA errou o número da sua reunião?](https://youtube.com/shorts/P5aDbX_AFR4) (2 min 31 s)

## Peça para a sua IA

Copie o texto de [kit/PEDIDO.md](kit/PEDIDO.md) e cole na IA que você já usa. Ela começa perguntando as definições.

## Quanto custa

O guia e o kit são grátis, e o kit não cobra por uso. A conversa com a IA conta no limite do plano que você já tem; confira o preço no site oficial dela. O conferidor roda no seu computador, sem internet e sem IA.

## O que vem no kit

Este kit serve para você descobrir, antes da reunião, quais números do relatório ninguém sabe explicar. Para isso, você recebe:

- **[Pedido pronto](kit/PEDIDO.md)**: faz a IA perguntar as definições e marcar o que não tem origem.
- **[Tabela de definições](kit/definicoes.csv)**: guarda a frase e o sistema oficial de cada medida.
- **[Tabela de endereços](kit/enderecos.csv)**: guarda de onde veio cada número e quem conferiu.
- **[Conferidor](kit/confere.py)**: lê o relatório e as tabelas e lista o que falta resolver.
- **[Lista de conferência](kit/CHECKLIST.md)**: oito itens para olhar antes de o relatório sair, sem instalar nada.
- **[Exemplos](exemplos/)**: um relatório inventado com dois números a resolver e a versão corrigida.
- **[Playbook](PLAYBOOK.md)**: da pasta vazia ao relatório conferido.
- **[Testes](testes/test_confere.py)**: 29 casos do conferidor.

---

## O processo, do início ao fim

1. 🧠 **Definir as medidas.** Uma linha por medida em `definicoes.csv`: a frase e o sistema oficial.
2. 🤖 **Pedir o relatório.** A IA segue o [pedido](kit/PEDIDO.md), escreve o texto e monta `enderecos.csv`.
3. 🧠 **Abrir o sistema.** Uma pessoa preenche `valor_no_sistema` e `conferido_por`.
4. ⚙️ **Conferir.** `python3 kit/confere.py relatorio.md --enderecos enderecos.csv --definicoes definicoes.csv`
5. 🧠 **Resolver ou tirar.** O número que ficou sem origem não vai para a reunião.

## Instalação técnica

Precisa de Python 3 (testado com 3.12 em Linux, 29/12/2026). Não há dependências.

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes

# exemplo com dois números a resolver (sai com código 1)
python3 kit/confere.py exemplos/relatorio-da-ia.md --enderecos exemplos/enderecos-da-ia.csv --definicoes exemplos/definicoes.csv

# o mesmo relatório, corrigido (sai com código 0)
python3 kit/confere.py exemplos/relatorio-corrigido.md --enderecos exemplos/enderecos-corrigidos.csv --definicoes exemplos/definicoes.csv
```

Em `relatorio.md` vai só o texto, sem os endereços ao lado dos números e sem a tabela; com eles, o conferidor cobra origem também dos números da conta (veja `exemplos/relatorio-com-enderecos.md`).

Em `enderecos.csv`, `frase` é a frase do relatório copiada inteira: é ela que liga o endereço ao número, e cada vez que um número aparece pede a sua linha.

| Resposta | O que quer dizer |
|---|---|
| `SEM ORIGEM` | o número não tem endereço para aquela frase |
| `SEM DEFINIÇÃO` | falta a frase ou o sistema oficial da medida |
| `FONTE TROCADA` | veio de um sistema que não é o oficial |
| `FALTA PREENCHER` | o endereço está incompleto |
| `NÃO BATE` | o valor anotado do sistema é outro |
| `DOIS VALORES` | a mesma medida, no mesmo período, tem dois valores |
| `FORMATO AMBÍGUO` | `12,000` ou `12.5`: escreva no formato brasileiro |
| `ORIGEM COMPLETA` | dá para refazer o caminho, e uma pessoa anotou o valor |

Código de saída: `0` tudo completo, `1` há número a resolver, `2` não deu para conferir.

**Limites.** O conferidor lê texto com números no formato brasileiro (`R$ 12.000,00`, `R$ 12 mil`, `18%`). Ele não abre o seu sistema, não sabe se o dado de lá está certo e não lê número por extenso ou dentro de imagem. Datas, anos (“em 2026”) e numeração ficam de fora e aparecem numa lista. Ele mostra a frase ao lado da medida, mas não entende se o endereço é de outra coisa: essa leitura é sua. Número arredondado é aceito dentro do arredondamento escrito: `R$ 1 mil` bate com `R$ 1.049,90`.

## Mais no INEMA.CLUB

Conteúdo aberto e gratuito em [inema.club](https://inema.club). Para apresentar o relatório já conferido: [Resultado Primeiro](https://inematds.github.io/resultado-primeiro/guia/).
