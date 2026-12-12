import datetime


class ValidationMixin:
    """Comportement réutilisable de validation du titre d’une tâche."""

    @staticmethod
    def valider_titre(titre: str) -> str:
        if not isinstance(titre, str) or not titre.strip():
            raise ValueError("Le titre de la tâche est obligatoire.")
        return titre.strip()


class HistoriqueMixin:
    """Conserve les descriptions remplacées lors des mises à jour."""

    def initialiser_historique(self) -> None:
        self._historique: list[dict[str, str]] = []

    @property
    def historique(self) -> tuple[dict[str, str], ...]:
        """Retourne l’historique sous forme de collection non modifiable."""
        return tuple(self._historique)

    def enregistrer_description(self) -> None:
        self._historique.append(
            {
                "date": datetime.datetime.now().isoformat(sep=" ", timespec="microseconds"),
                "description": self.description,
            }
        )

    def afficher_historique(self) -> None:
        if not self._historique:
            print("Aucune ancienne description.")
            return
        print(f"Historique de la tâche « {self.titre} » :")
        for version in self._historique:
            print(f"- [{version['date']}] {version['description']}")


class JournalisationMixin:
    """Affiche une trace horodatée pour une action sur la tâche."""

    def journaliser(self, action: str) -> None:
        horodatage = datetime.datetime.now().isoformat(sep=" ", timespec="microseconds")
        print(f"[Journal] {horodatage} — {action}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre: str, description: str) -> None:
        self._titre = self.valider_titre(titre)
        if not isinstance(description, str):
            raise TypeError("La description doit être une chaîne de caractères.")
        self.description = description
        self.date_creation = datetime.datetime.now()
        self.initialiser_historique()
        self.journaliser(f"Création de la tâche « {self.titre} »")

    @property
    def titre(self) -> str:
        return self._titre

    @titre.setter
    def titre(self, valeur: str) -> None:
        self._titre = self.valider_titre(valeur)

    def mettre_a_jour(self, description: str) -> None:
        if not isinstance(description, str):
            raise TypeError("La description doit être une chaîne de caractères.")
        if description == self.description:
            self.journaliser(f"Aucune modification de la tâche « {self.titre} »")
            return
        self.enregistrer_description()
        self.description = description
        self.journaliser(f"Mise à jour de la tâche « {self.titre} »")

    def __str__(self) -> str:
        return f"Tâche : {self.titre} — {self.description} (créée le {self.date_creation})"
