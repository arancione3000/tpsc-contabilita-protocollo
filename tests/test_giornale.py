import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADER = "scrittura;conto;dare;avere\n"
OK = "1;24.02;0,10;\n1;24.02;0,20;\n1;02.12;;0,30\n"


class TestGiornale(unittest.TestCase):
    def avvia(self, contenuto):
        with tempfile.TemporaryDirectory() as cartella:
            file = Path(cartella) / "giornale.csv"
            file.write_text(contenuto, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(ROOT / "controlla-giornale.py"), str(file)],
                text=True, capture_output=True, check=False,
            )

    def test_centesimi_esatti_e_bom(self):
        esito = self.avvia("\ufeff" + HEADER + OK)
        self.assertEqual(esito.returncode, 0, esito.stderr)

    def test_scritture_che_si_compensano_ma_non_quadrano_singolarmente(self):
        esito = self.avvia(HEADER + "1;24.02;100;\n2;02.12;;100\n")
        self.assertEqual(esito.returncode, 1)
        self.assertIn("Scrittura 1", esito.stderr)
        self.assertIn("Scrittura 2", esito.stderr)

    def test_conto_non_autorizzato_anche_se_quadra(self):
        esito = self.avvia(HEADER + OK.replace("24.02", "99.99"))
        self.assertEqual(esito.returncode, 1)
        self.assertIn("non presente nel piano", esito.stderr)

    def test_importo_non_valido_o_due_colonne_compilate(self):
        for riga in ["1;24.02;0.10;\n", "1;24.02;0;\n",
                      "1;24.02;0,30;0\n", "1;24.02;-0,30;\n",
                      "1;24.02;0,300;\n"]:
            with self.subTest(riga=riga):
                self.assertEqual(self.avvia(HEADER + riga).returncode, 1)

    def test_riga_fuori_ordine_o_con_campi_in_piu(self):
        esito = self.avvia(HEADER + OK.replace("1;", "2;") + OK + "1;24.02;1;;x\n")
        self.assertEqual(esito.returncode, 1)
        self.assertIn("non in ordine", esito.stderr)
        self.assertIn("quattro colonne", esito.stderr)

    def test_file_vuoto_o_formato_errato(self):
        self.assertEqual(self.avvia(HEADER).returncode, 1)
        self.assertEqual(self.avvia("conto;dare;avere\n").returncode, 2)
        self.assertEqual(self.avvia(HEADER + '"virgolette aperte\n').returncode, 2)


if __name__ == "__main__":
    unittest.main()
