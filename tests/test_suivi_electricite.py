import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "suivi_electricite.py"


class SuiviElectriciteTests(unittest.TestCase):
    def run_csv(self, contenu):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "releves.csv"
            chemin.write_text(contenu, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(chemin)],
                capture_output=True,
                text=True,
            )

    def test_calcul_exact_de_deux_periodes(self):
        result = self.run_csv("date,index_kwh\n2026-01-01,1.1\n2026-01-02,1.3\n2026-01-12,3.8\n")
        self.assertEqual(result.returncode, 0)
        self.assertIn("2026-01-01  2026-01-02      1  0.2", result.stdout)
        self.assertIn("2026-01-02  2026-01-12     10  2.5", result.stdout)

    def test_rejette_ordre_index_et_valeurs_invalides(self):
        for rows in [
            "2026-01-02,3\n2026-01-02,4\n",
            "2026-01-02,3\n2026-01-03,2\n",
            "2026-01-02,3\n2026-01-03,NaN\n",
            "2026-01-02,3\n2026-01-03,\n",
            "2026-01-02,3\n2026-01-03,1e9999\n",
            "20260102,3\n2026-01-03,4\n",
        ]:
            with self.subTest(rows=rows):
                result = self.run_csv("date,index_kwh\n" + rows)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Erreur", result.stderr)
                self.assertEqual(result.stdout, "")

    def test_rejette_entete_et_fichier_incomplet(self):
        for data in ["date,kwh\n2026-01-01,1\n", "date,index_kwh\n2026-01-01,1\n"]:
            with self.subTest(data=data):
                self.assertNotEqual(self.run_csv(data).returncode, 0)


if __name__ == "__main__":
    unittest.main()
