# Número com Origem

[![Número com Origem](guia/assets/banner-en.jpg)](https://inematds.github.io/numero-com-origem/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

> **Note:** the tables, the examples, the checker, and the video are in Portuguese. The checker only reads numbers in Brazilian format (12.000,00).

## What it is

The AI wrote your report, and someone is going to ask where a number came from. Número com Origem (Number with a Source) is a free kit for people who present, approve, or sign off on reports. It makes the AI ask what each measure means, records the address of each value (system, date, and calculation), and points out the numbers nobody can explain. You need the AI you already use and access to the system the data comes from.

## 📖 User guide

Complete guide, with the 3 questions and examples: **https://inematds.github.io/numero-com-origem/guia/en/**

🎬 Video: [Did the AI get your meeting number wrong?](https://youtube.com/shorts/P5aDbX_AFR4) (2 min 31 s)

## Ask your AI

Copy the text in [kit/PEDIDO.en.md](kit/PEDIDO.en.md) and paste it into the AI you already use. It starts by asking for the definitions.

## How much it costs

The guide and the kit are free, and the kit has no usage fees. Your conversation with the AI counts toward the limit of the plan you already have; check the price on its official website. The checker runs on your computer, with no internet and no AI.

## What's in the kit

This kit is for finding out, before the meeting, which numbers in the report nobody can explain. To do that, you get:

- **[Ready-made prompt](kit/PEDIDO.en.md)**: makes the AI ask for the definitions and flag anything that has no source.
- **[Definitions table](kit/definicoes.csv)**: keeps the sentence and the official system for each measure.
- **[Address table](kit/enderecos.csv)**: keeps where each number came from and who checked it.
- **[Checker](kit/confere.py)**: reads the report and the tables and lists what still needs to be resolved.
- **[Checklist](kit/CHECKLIST.en.md)**: eight items to look at before the report goes out, with nothing to install.
- **[Examples](exemplos/)**: a made-up report with two numbers to resolve, and the corrected version.
- **[Playbook](PLAYBOOK.en.md)**: from an empty folder to a checked report.
- **[Tests](testes/test_confere.py)**: 29 test cases for the checker.

---

## The process, from start to finish

1. 🧠 **Define the measures.** One line per measure in `definicoes.csv`: the sentence and the official system.
2. 🤖 **Prompt for the report.** The AI follows the [prompt](kit/PEDIDO.en.md), writes the text, and builds `enderecos.csv`.
3. 🧠 **Open the system.** A person fills in `valor_no_sistema` and `conferido_por`.
4. ⚙️ **Check.** `python3 kit/confere.py relatorio.md --enderecos enderecos.csv --definicoes definicoes.csv`
5. 🧠 **Resolve it or remove it.** A number left without a source does not go to the meeting.

## Technical setup

Requires Python 3 (tested with 3.12 on Linux, December 29, 2026). There are no dependencies.

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes

# exemplo com dois números a resolver (sai com código 1)
python3 kit/confere.py exemplos/relatorio-da-ia.md --enderecos exemplos/enderecos-da-ia.csv --definicoes exemplos/definicoes.csv

# o mesmo relatório, corrigido (sai com código 0)
python3 kit/confere.py exemplos/relatorio-corrigido.md --enderecos exemplos/enderecos-corrigidos.csv --definicoes exemplos/definicoes.csv
```

`relatorio.md` holds only the text, without the addresses next to the numbers and without the table; with them, the checker also asks for the source of the numbers in the calculation (see `exemplos/relatorio-com-enderecos.md`).

In `enderecos.csv`, `frase` is the full sentence copied from the report: it ties the address to the number, and each time a number appears it needs its own row.

| Response | What it means |
|---|---|
| `SEM ORIGEM` (NO SOURCE) | the number has no address for that sentence |
| `SEM DEFINIÇÃO` (NO DEFINITION) | the measure's sentence or official system is missing |
| `FONTE TROCADA` (WRONG SOURCE) | it came from a system that is not the official one |
| `FALTA PREENCHER` (NEEDS FILLING IN) | the address is incomplete |
| `NÃO BATE` (DOESN'T MATCH) | the value noted from the system is different |
| `DOIS VALORES` (TWO VALUES) | the same measure, in the same period, has two values |
| `FORMATO AMBÍGUO` (AMBIGUOUS FORMAT) | `12,000` or `12.5`: write it in Brazilian format |
| `ORIGEM COMPLETA` (COMPLETE SOURCE) | the path can be retraced, and a person noted the value |

Exit code: `0` everything is complete, `1` there is a number to resolve, `2` the check could not be run.

**Limits.** The checker reads text with numbers in Brazilian format (`R$ 12.000,00`, `R$ 12 mil`, `18%`). It does not open your system, does not know whether the data there is correct, and does not read numbers written out in words or inside images. Dates, years (“em 2026”), and numbering are left out and appear in a list. It shows the sentence next to the measure, but it cannot tell whether the address belongs to something else: that reading is up to you. A rounded number is accepted within the rounding as written: `R$ 1 mil` matches `R$ 1.049,90`.

## More at INEMA.CLUB

Open, free content at [inema.club](https://inema.club). To present your checked report: [Resultado Primeiro](https://inematds.github.io/resultado-primeiro/guia/en/).
