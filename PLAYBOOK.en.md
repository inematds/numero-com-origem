# Playbook: from empty folder to checked report

**🇺🇸 English · [Guide](https://inematds.github.io/numero-com-origem/guia/en/) · [README](README.en.md)**

> Note: the kit files are in Portuguese.

## 1. The folder

```
numero-com-origem/
  kit/        PEDIDO.md · CHECKLIST.md · definicoes.csv · enderecos.csv · confere.py
  exemplos/   a report with a problem and the same report corrected
  testes/     test_confere.py
```

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes      # ends with OK
mkdir meu-relatorio && cp kit/definicoes.csv kit/enderecos.csv meu-relatorio/
```

## 2. Define the measures

Open `meu-relatorio/definicoes.csv` in a spreadsheet. One row per measure: `medida;definicao;sistema_oficial`.
The definition says what counts **and what doesn't**. The person accountable for the number decides, not the AI.

## 3. Request the report

Paste the text from [kit/PEDIDO.md](kit/PEDIDO.md) into your AI and give it the definitions and the data exported from the system.
Save the text to `meu-relatorio/relatorio.md` and the table to `meu-relatorio/enderecos.csv`.

## 4. Open the system

A person fills in `valor_no_sistema` and `conferido_por` while looking at the system. If the AI fills them in, the check doesn't count.

## 5. Run the checker

```bash
python3 kit/confere.py meu-relatorio/relatorio.md \
  --enderecos meu-relatorio/enderecos.csv --definicoes meu-relatorio/definicoes.csv
```

| Response | What to do |
|---|---|
| SEM ORIGEM (no source) | find out where it came from or remove it |
| SEM DEFINIÇÃO (no definition) | write the measure's sentence and the official system |
| FONTE TROCADA (wrong source) | get the value from the official system |
| FALTA PREENCHER (still to be filled in) | complete the address |
| NÃO BATE (doesn't match) | correct the report using the system's value |
| DOIS VALORES (two values) | decide which one applies to that period |
| ORIGEM COMPLETA (source complete) | good to go; the person who checked it is accountable for it |

Exit code `0`: all complete. `1`: there is a number to resolve. `2`: the check could not be run.

## 6. Repeat every month

Keep `definicoes.csv` and swap only the report and the addresses. If a definition changed, say so in the report: last month's number was produced under a different rule.

## 7. Schedule it (optional)

The checker can block the send step in a script of yours: `python3 kit/confere.py … || exit 1`. Step 4 is still done by a person.
