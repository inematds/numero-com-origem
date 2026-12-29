# Número com Origem

[![Número com Origem](guia/assets/banner-es.jpg)](https://inematds.github.io/numero-com-origem/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

> **Aviso:** las tablas, los ejemplos, el verificador y el video están en portugués. El verificador solo lee números en formato brasileño (12.000,00).

## Qué es

La IA hizo tu informe y alguien va a preguntar de dónde salió un número. Número com Origem es un kit gratuito para quien presenta, aprueba o firma informes. Hace que la IA pregunte qué significa cada medida, guarda la dirección de cada valor (sistema, fecha y cálculo) y señala los números que nadie sabe explicar. Necesitas la IA que ya usas y acceso al sistema de donde salen los datos.

## 📖 Guía de uso

Guía completa, con las 3 preguntas y ejemplos: **https://inematds.github.io/numero-com-origem/guia/es/**

🎬 Video, en portugués: [A IA errou o número da sua reunião?](https://youtube.com/shorts/P5aDbX_AFR4) (2 min 31 s)

## Pídeselo a tu IA

Copia el texto de [kit/PEDIDO.es.md](kit/PEDIDO.es.md) y pégalo en la IA que ya usas. Empieza preguntando las definiciones.

## Cuánto cuesta

La guía y el kit son gratuitos, y el kit no cobra por uso. La conversación con la IA se descuenta del límite del plan que ya tienes; consulta el precio en su sitio oficial. El verificador se ejecuta en tu computadora, sin internet y sin IA.

## Qué incluye el kit

Este kit sirve para que descubras, antes de la reunión, qué números del informe nadie sabe explicar. Para eso, recibes:

- **[Instrucción lista](kit/PEDIDO.es.md)**: hace que la IA pregunte las definiciones y marque lo que no tiene origen.
- **[Tabla de definiciones](kit/definicoes.csv)**: guarda la frase y el sistema oficial de cada medida.
- **[Tabla de direcciones](kit/enderecos.csv)**: guarda de dónde salió cada número y quién lo revisó.
- **[Verificador](kit/confere.py)**: lee el informe y las tablas y enumera lo que falta resolver.
- **[Lista de verificación](kit/CHECKLIST.es.md)**: ocho puntos para revisar antes de que salga el informe, sin instalar nada.
- **[Ejemplos](exemplos/)**: un informe inventado con dos números por resolver y la versión corregida.
- **[Playbook](PLAYBOOK.es.md)**: de la carpeta vacía al informe verificado.
- **[Pruebas](testes/test_confere.py)**: 29 casos del verificador.

---

## El proceso, de principio a fin

1. 🧠 **Definir las medidas.** Una línea por medida en `definicoes.csv`: la frase y el sistema oficial.
2. 🤖 **Pedir el informe.** La IA sigue la [instrucción](kit/PEDIDO.es.md), escribe el texto y arma `enderecos.csv`.
3. 🧠 **Abrir el sistema.** Una persona completa `valor_no_sistema` y `conferido_por`.
4. ⚙️ **Verificar.** `python3 kit/confere.py relatorio.md --enderecos enderecos.csv --definicoes definicoes.csv`
5. 🧠 **Resolver o quitar.** El número que quedó sin origen no va a la reunión.

## Instalación técnica

Necesitas Python 3 (probado con 3.12 en Linux, 29/12/2026). No hay dependencias.

```bash
git clone https://github.com/inematds/numero-com-origem.git
cd numero-com-origem
python3 -m unittest discover -s testes

# ejemplo con dos números por resolver (termina con código 1)
python3 kit/confere.py exemplos/relatorio-da-ia.md --enderecos exemplos/enderecos-da-ia.csv --definicoes exemplos/definicoes.csv

# el mismo informe, corregido (termina con código 0)
python3 kit/confere.py exemplos/relatorio-corrigido.md --enderecos exemplos/enderecos-corrigidos.csv --definicoes exemplos/definicoes.csv
```

En `relatorio.md` va solo el texto, sin las direcciones al lado de los números y sin la tabla; con ellas, el verificador también pide el origen de los números del cálculo (mira `exemplos/relatorio-com-enderecos.md`).

En `enderecos.csv`, `frase` es la frase completa copiada del informe: une la dirección con el número, y cada vez que aparece un número necesita su propia línea.

| Respuesta | Qué quiere decir |
|---|---|
| `SEM ORIGEM` (sin origen) | el número no tiene dirección para esa frase |
| `SEM DEFINIÇÃO` (sin definición) | falta la frase o el sistema oficial de la medida |
| `FONTE TROCADA` (fuente cambiada) | salió de un sistema que no es el oficial |
| `FALTA PREENCHER` (falta completar) | la dirección está incompleta |
| `NÃO BATE` (no coincide) | el valor anotado del sistema es otro |
| `DOIS VALORES` (dos valores) | la misma medida, en el mismo período, tiene dos valores |
| `FORMATO AMBÍGUO` (formato ambiguo) | `12,000` o `12.5`: escríbelo en formato brasileño |
| `ORIGEM COMPLETA` (origen completo) | se puede rehacer el camino, y una persona anotó el valor |

Código de salida: `0` todo completo, `1` hay números por resolver, `2` no se pudo verificar.

**Límites.** El verificador lee texto con números en formato brasileño (`R$ 12.000,00`, `R$ 12 mil`, `18%`). No abre tu sistema, no sabe si el dato que está allí es correcto y no lee números escritos con palabras o dentro de imágenes. Las fechas, los años (“em 2026”) y la numeración quedan fuera y aparecen en una lista. Muestra la frase junto a la medida, pero no entiende si la dirección corresponde a otra cosa: esa lectura te toca a ti. Un número redondeado se acepta dentro del redondeo escrito: `R$ 1 mil` coincide con `R$ 1.049,90`.

## Más en INEMA.CLUB

Contenido abierto y gratuito en [inema.club](https://inema.club). Para presentar el informe ya verificado: [Resultado Primeiro](https://inematds.github.io/resultado-primeiro/guia/es/).
