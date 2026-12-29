# Playbook: da pasta vazia ao relatório conferido

**🇧🇷 Português · [Guia](https://inematds.github.io/numero-com-origem/guia/) · [README](README.md)**

## 1. A pasta

```
numero-com-origem/
  kit/        PEDIDO.md · CHECKLIST.md (e .en/.es) · definicoes.csv · enderecos.csv · confere.py
  exemplos/   um relatório com problema e o mesmo relatório corrigido
  testes/     test_confere.py
```

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes      # termina em OK
mkdir meu-relatorio && cp kit/definicoes.csv kit/enderecos.csv meu-relatorio/
```

## 2. Defina as medidas

Abra `meu-relatorio/definicoes.csv` numa planilha. Uma linha por medida: `medida;definicao;sistema_oficial`.
A definição diz o que conta **e o que não conta**. Quem decide é a pessoa que responde pelo número, não a IA.

## 3. Peça o relatório

Cole o texto de [kit/PEDIDO.md](kit/PEDIDO.md) na sua IA e entregue as definições e os dados exportados do sistema.
Salve o texto em `meu-relatorio/relatorio.md` e a tabela em `meu-relatorio/enderecos.csv`.

Em `relatorio.md` vai só o texto, sem os endereços ao lado dos números e sem a tabela; com eles, o conferidor cobra origem também dos números da conta (veja `exemplos/relatorio-com-enderecos.md`).

Em `enderecos.csv`, `frase` é a frase do relatório copiada inteira: é ela que liga o endereço ao número, e cada vez que um número aparece pede a sua linha.

## 4. Abra o sistema

Uma pessoa preenche `valor_no_sistema` e `conferido_por`, olhando o sistema. Se a IA preencher, a conferência não vale.

## 5. Rode o conferidor

```bash
python3 kit/confere.py meu-relatorio/relatorio.md \
  --enderecos meu-relatorio/enderecos.csv --definicoes meu-relatorio/definicoes.csv
```

| Resposta | O que fazer |
|---|---|
| SEM ORIGEM | descobrir de onde veio ou tirar |
| SEM DEFINIÇÃO | escrever a frase da medida e o sistema oficial |
| FONTE TROCADA | buscar o valor no sistema oficial |
| FALTA PREENCHER | completar o endereço |
| NÃO BATE | corrigir o relatório pelo valor do sistema |
| DOIS VALORES | decidir qual vale naquele período |
| FORMATO AMBÍGUO | escrever no formato brasileiro: 12.000,00 |
| ORIGEM COMPLETA | pode ir; a pessoa que conferiu responde por ele |

Saída `0`: todos completos. `1`: há número a resolver. `2`: não deu para conferir.

## 6. Repita todo mês

Guarde `definicoes.csv` e troque só o relatório e os endereços. Mudou a definição, avise no relatório: o número do mês passado foi feito com outra regra.

## 7. Agendar (opcional)

O conferidor pode barrar o envio num script seu: `python3 kit/confere.py … || exit 1`. O passo 4 continua com uma pessoa.
