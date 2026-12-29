# Playbook: de la carpeta vacía al informe verificado

**🇪🇸 Español · [Guía](https://inematds.github.io/numero-com-origem/guia/es/) · [README](README.es.md)**

> Aviso: las tablas, los ejemplos, el verificador y el video están en portugués, y el verificador solo lee números en formato brasileño (12.000,00).

## 1. La carpeta

```
numero-com-origem/
  kit/        PEDIDO.es.md · CHECKLIST.es.md · definicoes.csv · enderecos.csv · confere.py
  exemplos/   um relatório com problema e o mesmo relatório corrigido
  testes/     test_confere.py
```

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes      # termina en OK
mkdir meu-relatorio && cp kit/definicoes.csv kit/enderecos.csv meu-relatorio/
```

## 2. Define las medidas

Abre `meu-relatorio/definicoes.csv` en una hoja de cálculo. Una línea por medida: `medida;definicao;sistema_oficial`.
La definición dice qué cuenta **y qué no cuenta**. Quien decide es la persona que responde por el número, no la IA.

## 3. Pide el informe

Pega el texto de [kit/PEDIDO.es.md](kit/PEDIDO.es.md) en tu IA y entrégale las definiciones y los datos exportados del sistema.
Guarda el texto en `meu-relatorio/relatorio.md` y la tabla en `meu-relatorio/enderecos.csv`.

En `relatorio.md` va solo el texto, sin las direcciones al lado de los números y sin la tabla; con ellas, el verificador también pide el origen de los números del cálculo (mira `exemplos/relatorio-com-enderecos.md`).

En `enderecos.csv`, `frase` es la frase completa copiada del informe: une la dirección con el número, y cada vez que aparece un número necesita su propia línea.

## 4. Abre el sistema

Una persona completa `valor_no_sistema` y `conferido_por`, mirando el sistema. Si los completa la IA, la verificación no vale.

## 5. Ejecuta el verificador

```bash
python3 kit/confere.py meu-relatorio/relatorio.md \
  --enderecos meu-relatorio/enderecos.csv --definicoes meu-relatorio/definicoes.csv
```

| Respuesta | Qué hacer |
|---|---|
| SEM ORIGEM (sin origen) | averiguar de dónde salió o quitarlo |
| SEM DEFINIÇÃO (sin definición) | escribir la frase de la medida y el sistema oficial |
| FONTE TROCADA (fuente cambiada) | buscar el valor en el sistema oficial |
| FALTA PREENCHER (falta completar) | completar la dirección |
| NÃO BATE (no coincide) | corregir el informe con el valor del sistema |
| DOIS VALORES (dos valores) | decidir cuál vale en ese período |
| FORMATO AMBÍGUO (formato ambiguo) | escribir en formato brasileño: 12.000,00 |
| ORIGEM COMPLETA (origen completo) | se puede enviar; la persona que lo verificó responde por él |

Salida `0`: todos completos. `1`: hay algún número por resolver. `2`: no se pudo verificar.

## 6. Repite cada mes

Conserva `definicoes.csv` y cambia solo el informe y las direcciones. Si cambió la definición, avísalo en el informe: el número del mes pasado se hizo con otra regla.

## 7. Programar (opcional)

El verificador puede frenar el envío en un script tuyo: `python3 kit/confere.py … || exit 1`. El paso 4 sigue a cargo de una persona.
