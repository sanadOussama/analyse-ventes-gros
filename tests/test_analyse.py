import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from analyse import generate_sales, summarize


class TestAnalyse(unittest.TestCase):
    def test_summary(self) -> None:
        result = summarize(generate_sales())
        self.assertGreater(result["chiffre_affaires"], 0)
        self.assertGreater(result["prevision_mois_suivant"], 0)
        self.assertEqual(len(result["meilleurs_clients"]), 5)
        self.assertEqual(len(result["meilleurs_produits"]), 5)


if __name__ == "__main__":
    unittest.main()
