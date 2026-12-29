# Playbook: from empty folder to checked report

**🇺🇸 English · [Guide](https://inematds.github.io/numero-com-origem/guia/en/) · [README](README.en.md)**

The tables, the examples, the checker and the video are in Portuguese, and the checker only reads numbers in Brazilian format (12.000,00).

## 1. The folder

```
numero-com-origem/
  kit/        PEDIDO.en.md · CHECKLIST.en.md · definicoes.csv · enderecos.csv · confere.py
  exemplos/   um relatório com problema e o mesmo relatório corrigido
  testes/     test_confere.py
```

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes      # termina em OK
mkdir meu-relatorio && cp kit/definicoes.csv kit/enderecos.csv meu-relatorio/
```

## 2. Define the measures

Open `meu-relatorio/definicoes.csv` in a spreadsheet. One row per measure: `medida;definicao;sistema_oficial`.
The definition says what counts **and what does not count**. The person who answers for the number decides, not the AI.

## 3. Ask for the report

Paste the text from [kit/PEDIDO.en.md](kit/PEDIDO.en.md) into your AI and give it the definitions and the data exported from the system.
Save the text to `meu-relatorio/relatorio.md` and the table to `meu-relatorio/enderecos.csv`.

`relatorio.md` holds only the text, without the addresses next to the numbers and without the table; with them, the checker also asks for the source of the numbers in the calculation (see `exemplos/relatorio-com-enderecos.md`).

In `enderecos.csv`, `frase` is the full sentence copied from the report: it ties the address to the number, and each time a number appears it needs its own row.

## 4. Open the system

A person fills in `valor_no_sistema` and `conferido_por`, looking at the system. If the AI fills them in, the check does not count.

## 5. Run the checker

```bash
python3 kit/confere.py meu-relatorio/relatorio.md \
  --enderecos meu-relatorio/enderecos.csv --definicoes meu-relatorio/definicoes.csv
```

| Response | What to do |
|---|---|
| SEM ORIGEM (NO SOURCE) | find out where it came from or remove it |
| SEM DEFINIÇÃO (NO DEFINITION) | write the measure's sentence and the official system |
| FONTE TROCADA (WRONG SOURCE) | get the value from the official system |
| FALTA PREENCHER (FIELDS MISSING) | complete the address |
| NÃO BATE (MISMATCH) | correct the report using the system's value |
| DOIS VALORES (TWO VALUES) | decide which one applies to that period |
| FORMATO AMBÍGUO (AMBIGUOUS FORMAT) | write it in Brazilian format: 12.000,00 |
| ORIGEM COMPLETA (SOURCE COMPLETE) | it can go out; the person who checked it answers for it |

Exit code `0`: all complete. `1`: there is a number to resolve. `2`: the check could not be run.

## 6. Repeat every month

Keep `definicoes.csv` and change only the report and the addresses. If a definition changed, say so in the report: last month's number was produced under a different rule.

## 7. Schedule (optional)

The checker can block sending in a script of yours: `python3 kit/confere.py … || exit 1`. Step 4 is still done by a person.
