# Número com Origem

[![Número com Origem](guia/assets/banner-en.jpg)](https://inematds.github.io/numero-com-origem/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

AI wrote your report, and someone is going to ask where a number came from. Número com Origem (a number with a source) is a free kit for people who present, approve or sign reports. It makes the AI ask what each metric means, keeps the address of every value (system, date and calculation) and points out the numbers nobody can explain. You need the AI you already use and access to the system the data comes from.

The video and the kit files are in Portuguese.

## 📖 User guide

Full guide, with the 3 questions and examples: **https://inematds.github.io/numero-com-origem/guia/en/**

🎬 Video (in Portuguese): [Did AI get the number in your meeting wrong?](https://youtube.com/shorts/P5aDbX_AFR4) (2 min 31 s)

## Ask your AI

Copy the text in [kit/PEDIDO.md](kit/PEDIDO.md) and paste it into the AI you already use. It starts by asking for the definitions.

## How much it costs

The guide and the kit are free, and the kit has no usage fees. The conversation with the AI counts toward the limit of the plan you already have; check the price on its official website. The checker runs on your computer, with no internet and no AI.

## What's in the kit

This kit is for finding out, before the meeting, which numbers in the report nobody can explain. To do that, you get:

- **[Ready-made prompt](kit/PEDIDO.md)**: makes the AI ask for the definitions and flag anything without a source.
- **[Definitions table](kit/definicoes.csv)**: keeps the description and the official system for each metric.
- **[Address table](kit/enderecos.csv)**: keeps track of where each number came from and who checked it.
- **[Checker](kit/confere.py)**: reads the report and the tables and lists what still needs to be resolved.
- **[Checklist](kit/CHECKLIST.md)**: eight items to review before the report goes out, with nothing to install.
- **[Examples](exemplos/)**: a made-up report with two numbers to resolve, and the corrected version.
- **[Playbook](PLAYBOOK.en.md)**: from an empty folder to a checked report.
- **[Tests](testes/test_confere.py)**: 18 test cases for the checker.

---

## The process, from start to finish

1. 🧠 **Define the metrics.** One line per metric in `definicoes.csv`: the description and the official system.
2. 🤖 **Ask for the report.** The AI follows [the prompt](kit/PEDIDO.md), writes the text and builds `enderecos.csv`.
3. 🧠 **Open the system.** A person fills in `valor_no_sistema` (value in the system) and `conferido_por` (checked by).
4. ⚙️ **Run the check.** `python3 kit/confere.py relatorio.md --enderecos enderecos.csv --definicoes definicoes.csv`
5. 🧠 **Resolve it or remove it.** A number left without a source doesn't go to the meeting.

## Technical setup

You need Python 3 (tested with 3.12 on Linux, December 29, 2026). There are no dependencies.

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes

# example with two numbers to resolve (exits with code 1)
python3 kit/confere.py exemplos/relatorio-da-ia.md --enderecos exemplos/enderecos-da-ia.csv --definicoes exemplos/definicoes.csv

# the same report, corrected (exits with code 0)
python3 kit/confere.py exemplos/relatorio-corrigido.md --enderecos exemplos/enderecos-corrigidos.csv --definicoes exemplos/definicoes.csv
```

| Response | What it means |
|---|---|
| `SEM ORIGEM` (no source) | the number isn't in the address table |
| `SEM DEFINIÇÃO` (no definition) | the metric's description or official system is missing |
| `FONTE TROCADA` (wrong source) | it came from a system other than the official one |
| `FALTA PREENCHER` (needs filling in) | the address is incomplete |
| `NÃO BATE` (doesn't match) | the value recorded from the system is different |
| `DOIS VALORES` (two values) | the same metric, in the same period, has two values |
| `ORIGEM COMPLETA` (source complete) | the path can be retraced, and a person has recorded the value |

Exit code: `0` everything is complete, `1` there are numbers to resolve, `2` the check couldn't be run.

**Limitations.** The checker reads text with numbers in Brazilian format (`R$ 12.000,00`, `R$ 12 mil`, `18%`). It doesn't open your system, doesn't know whether the data there is correct, and doesn't read numbers written out in words or inside images. Dates, years and numbering are left out and shown in a list. A rounded number is accepted within the precision it's written with: `R$ 1 mil` matches `R$ 1.049,90`.

## More at INEMA.CLUB

Free and open content at [inema.club](https://inema.club). To present your checked report: [Resultado Primeiro](https://inematds.github.io/resultado-primeiro/guia/en/).
