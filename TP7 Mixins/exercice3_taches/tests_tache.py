import unittest
from contextlib import redirect_stdout
from io import StringIO

from tache import Tache


class TestTache(unittest.TestCase):
    def test_creation_refuse_titre_vide(self) -> None:
        for titre in ("", "   ", None):
            with self.subTest(titre=titre), self.assertRaises(ValueError):
                Tache(titre, "Description")

    def test_titre_reste_valide_apres_creation(self) -> None:
        tache = Tache("Rapport", "Version initiale")
        with self.assertRaises(ValueError):
            tache.titre = "  "
        self.assertEqual(tache.titre, "Rapport")

    def test_mise_a_jour_conserve_la_version_precedente(self) -> None:
        tache = Tache("Rapport", "Brouillon")
        tache.mettre_a_jour("Version finale")
        self.assertEqual(tache.description, "Version finale")
        self.assertEqual(len(tache.historique), 1)
        self.assertEqual(tache.historique[0]["description"], "Brouillon")
        self.assertIn("date", tache.historique[0])

    def test_mise_a_jour_identique_ne_cree_pas_de_version(self) -> None:
        tache = Tache("Rapport", "Brouillon")
        tache.mettre_a_jour("Brouillon")
        self.assertEqual(tache.historique, ())

    def test_journal_affiche_creation_et_modification(self) -> None:
        sortie = StringIO()
        with redirect_stdout(sortie):
            tache = Tache("Rapport", "Brouillon")
            tache.mettre_a_jour("Final")
        self.assertIn("Création de la tâche", sortie.getvalue())
        self.assertIn("Mise à jour de la tâche", sortie.getvalue())
        self.assertIsNotNone(tache.date_creation)


if __name__ == "__main__":
    unittest.main()
