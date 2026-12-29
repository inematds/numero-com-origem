import subprocess, sys, unittest
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "kit"))
import confere as c  # noqa: E402

DEF = [{"medida": "receita", "definicao": "serviço entregue", "sistema_oficial": "Contabilidade"}]


def e(numero="R$ 1 mil", **k):
    return dict(dict(numero=numero, medida="Receita", periodo="março", sistema="contabilidade", data="31/03/2026",
                     conta="12.000 / 12", valor_no_sistema="R$ 1.000,00", conferido_por="Ana"), **k)


def sit(texto, *ends, defs=DEF):
    return [s[0] for s in c.confere(texto, list(ends), defs)[0]]


class Confere(unittest.TestCase):
    def test_completo(self): self.assertEqual(sit("Receita de R$ 1 mil", e()), ["ORIGEM COMPLETA"])
    def test_outro_jeito_de_escrever(self): self.assertEqual(sit("Receita de R$ 1.000,00", e()), ["ORIGEM COMPLETA"])
    def test_sem_origem(self): self.assertEqual(sit("Caiu 18%", e()), ["SEM ORIGEM"])
    def test_unidade_importa(self): self.assertEqual(sit("São 1.000 clientes", e()), ["SEM ORIGEM"])
    def test_sem_definicao(self): self.assertEqual(sit("R$ 1 mil", e(medida="lucro")), ["SEM DEFINIÇÃO"])
    def test_definicao_dupla(self): self.assertEqual(sit("R$ 1 mil", e(), defs=DEF * 2), ["SEM DEFINIÇÃO"])
    def test_fonte_trocada(self): self.assertEqual(sit("R$ 1 mil", e(sistema="Vendas")), ["FONTE TROCADA"])
    def test_falta_conferir(self): self.assertEqual(sit("R$ 1 mil", e(conferido_por="")), ["FALTA PREENCHER"])
    def test_nao_bate(self): self.assertEqual(sit("R$ 1 mil", e(valor_no_sistema="R$ 3.000,00")), ["NÃO BATE"])
    def test_arredondado_bate(self): self.assertEqual(sit("R$ 1 mil", e(valor_no_sistema="R$ 1.049,90")), ["ORIGEM COMPLETA"])
    def test_negativo_nao_bate(self): self.assertEqual(sit("R$ 1 mil", e(valor_no_sistema="-R$ 1.000,00")), ["NÃO BATE"])
    def test_dois_valores(self):
        self.assertEqual(sit("R$ 1 mil e R$ 2 mil", e(), e("R$ 2 mil", valor_no_sistema="R$ 2.000,00")), ["DOIS VALORES"] * 2)

    def test_data_e_ano_ficam_de_fora_mas_aparecem(self):
        s, fora, _ = c.confere("1. Em 31/03/2026 e em 2025, R$ 1 mil", [e()], DEF)
        self.assertEqual((len(s), [f[1] for f in fora]), (1, ["1.", "31/03/2026", "2025"]))

    # os casos em que uma versão anterior aprovava o que não devia
    def test_valor_repetido_pede_uma_linha_por_vez(self):
        for t in ("Receita: R$ 1 mil\nCusto: R$ 1 mil", "Receita de R$ 1 mil e custo de R$ 1 mil",
                  "Receita: R$ 1 mil\nCusto: R$ 1 mil (igual à receita)", "Receita: R$ 1 mil\nA receita de R$ 1 mil subiu"):
            self.assertEqual(sit(t, e()), ["ORIGEM COMPLETA", "REPETIDO"], t)

    def test_uma_linha_por_vez_na_ordem(self):
        d = DEF + [{"medida": "custo", "definicao": "o que saiu", "sistema_oficial": "Contabilidade"}]
        s = c.confere("Receita: R$ 1 mil\nCusto: R$ 1 mil", [e(), e(medida="custo")], d)[0]
        self.assertEqual([(x[0], x[2], x[3][:5]) for x in s], [("ORIGEM COMPLETA", [1], "Recei"), ("ORIGEM COMPLETA", [2], "custo")])

    def test_quantidade_no_titulo(self):
        for t in ("# 350 clientes ativos", "# 1.200 clientes", "USD1200 de custo"):
            self.assertEqual(sit(t, e()), ["SEM ORIGEM"], t)

    def test_tres_casas_decimais(self):
        x = e("0,125%", valor_no_sistema="0,125%")
        self.assertEqual(sit("Taxa: 0,125%", x), ["ORIGEM COMPLETA"])
        self.assertEqual(sit("Taxa: 12,1250%", e("12,1250%", valor_no_sistema="12,1250%")), ["ORIGEM COMPLETA"])

    def test_marca_sem_origem(self):
        self.assertEqual(sit("Receita: R$ 1 mil\nMargem: [SEM ORIGEM]", e()), ["SEM ORIGEM", "ORIGEM COMPLETA"])

    def test_quantidade_nao_e_ano(self):
        for t in ("Clientes ativos: 2026", "São 2026 clientes", "Chegamos em 2026 clientes"):
            self.assertEqual(sit(t, e()), ["SEM ORIGEM"], t)

    def test_formato_de_fora_nao_vira_outro_valor(self):
        for t in ("R$ 12,000", "US$ 1,200.50", "caiu 12.5%"):
            self.assertEqual(sit(t, e()), ["FORMATO AMBÍGUO"], t)
        self.assertIsNone(c.le_numero("R$ 12,000"))

    def test_formatos(self):
        for t, v in {"R$ 1,2 milhão": 1200000, "R$ 12.000": 12000, "US$ 3 bi": 3 * 10**9, "1200": 1200, "−5%": -5}.items():
            self.assertEqual(c.le_numero(t)[1], v, t)

    def roda(self, rel, end):
        x = RAIZ / "exemplos"
        r = subprocess.run([sys.executable, str(RAIZ / "kit/confere.py"), str(x / rel), "--enderecos", str(x / end),
                            "--definicoes", str(x / "definicoes.csv")], capture_output=True, text=True)
        return r.returncode, r.stdout

    def test_exemplo_da_ia(self):
        cod, t = self.roda("relatorio-da-ia.md", "enderecos-da-ia.csv")
        self.assertEqual(cod, 1)
        self.assertIn("FONTE TROCADA: R$ 12 mil", t); self.assertIn("SEM ORIGEM: 18%", t)
        self.assertIn("1 com origem completa, 2 a resolver", t)

    def test_exemplo_corrigido(self): self.assertEqual(self.roda("relatorio-corrigido.md", "enderecos-corrigidos.csv")[0], 0)

    def test_sem_numero_nao_aprova(self):
        self.assertEqual(self.roda(RAIZ / "exemplos/relatorio-sem-numero.md", "enderecos-da-ia.csv")[0], 2)

    def test_modelo_em_branco_nao_aprova(self):
        self.assertEqual(self.roda("relatorio-da-ia.md", RAIZ / "kit/enderecos.csv")[0], 1)


if __name__ == "__main__":
    unittest.main()
