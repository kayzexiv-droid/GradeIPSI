"""Tests des calculs de notes, sans lancement de l'interface."""

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from gradeipsi.app_data import calculate_weighted_metrics

try:
    from gradeipsi.grade_widgets import YearTabWidget
except ModuleNotFoundError as error:
    if error.name != "PySide6":
        raise
    YearTabWidget = None


class CalculsBlocTests(unittest.TestCase):
    def test_moyenne_ponderee_complete(self):
        result = calculate_weighted_metrics([(1, 10), (3, 14)])
        self.assertEqual(result["provisional_average"], 13)
        self.assertEqual(result["complete_average"], 13)
        self.assertEqual(result["completion_pct"], 100)
        self.assertTrue(result["validation_pass"])
        self.assertIsNone(result["target_needed"])

    def test_poids_non_normalises(self):
        result = calculate_weighted_metrics([(90, 10), (100, 20)])
        self.assertAlmostEqual(result["complete_average"], 2900 / 190)

    def test_notes_manquantes_et_objectif(self):
        result = calculate_weighted_metrics([(1, 12), (3, None)], target=15)
        self.assertEqual(result["provisional_average"], 12)
        self.assertIsNone(result["complete_average"])
        self.assertEqual(result["completion_pct"], 25)
        self.assertEqual(result["target_needed"], 16)
        self.assertFalse(result["validation_pass"])

    def test_objectif_inatteignable_reste_affiche(self):
        result = calculate_weighted_metrics([(1, 0), (1, None)], target=15)
        self.assertEqual(result["target_needed"], 30)

    def test_notes_invalides_sont_absentes(self):
        for grade in (-1, 21, "invalide", float("nan"), float("inf")):
            with self.subTest(grade=grade):
                result = calculate_weighted_metrics([(1, grade)])
                self.assertEqual(result["missing_count"], 1)
                self.assertIsNone(result["provisional_average"])

    def test_limites_des_notes_et_seuil_optionnel(self):
        result = calculate_weighted_metrics([(1, 0), (1, 20)])
        self.assertEqual(result["complete_average"], 10)
        self.assertTrue(result["validation_pass"])
        result = calculate_weighted_metrics([(1, 0), (1, 20)], module_minimum=6)
        self.assertFalse(result["module_minimum_met"])
        self.assertFalse(result["validation_pass"])
        result = calculate_weighted_metrics([(1, 6), (1, 14)], module_minimum=6)
        self.assertTrue(result["validation_pass"])

    def test_liste_vide_et_poids_nuls(self):
        for values in ([], [(0, 15)], [(-1, 15)]):
            with self.subTest(values=values):
                result = calculate_weighted_metrics(values)
                self.assertIsNone(result["provisional_average"])
                self.assertIsNone(result["complete_average"])
                self.assertEqual(result["completion_pct"], 0)
                self.assertFalse(result["validation_pass"])


@unittest.skipIf(YearTabWidget is None, "PySide6 est nécessaire aux calculs annuels")
class CalculsAnneeTests(unittest.TestCase):
    def test_blocs_incomplets_alternance_et_ects(self):
        def block(name, ects, values):
            return SimpleNamespace(
                block_data={"name": name, "ects": ects},
                get_block_metrics=lambda **kwargs: calculate_weighted_metrics(values, **kwargs),
            )

        year = SimpleNamespace(
            settings_provider=lambda: {"validation_threshold": 10},
            block_widgets=[
                block("Complet", 10, [(1, 12)]),
                block("Incomplet", 20, [(1, 8), (1, None)]),
                block("Hors ECTS", 0, [(1, 20)]),
            ],
            year_config={"alternance_ects": 10},
            inp_alternance=SimpleNamespace(text=lambda: "14"),
        )
        result = YearTabWidget.get_year_metrics(year)
        self.assertEqual(result["provisional_average"], (12 * 10 + 8 * 10 + 14 * 10) / 30)
        self.assertEqual(result["complete_average"], 13)
        self.assertEqual(result["ects_evaluated"], 20)
        self.assertEqual(result["ects_acquired_estimated"], 20)
        self.assertEqual(result["completion_pct"], 75)
        self.assertEqual(result["total_possible_ects"], 40)


if __name__ == "__main__":
    unittest.main()
