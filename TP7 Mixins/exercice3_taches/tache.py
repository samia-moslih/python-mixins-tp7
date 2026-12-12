import datetime


class ValidationMixin:
    def valider(self) -> None:
        """TODO : refuser un titre absent ou composé uniquement d’espaces."""
        raise NotImplementedError


class HistoriqueMixin:
    def initialiser_historique(self) -> None:
        """TODO : préparer une collection pour les anciennes descriptions."""
        raise NotImplementedError

    def enregistrer_description(self) -> None:
        """TODO : ajouter la version actuelle de la description à l’historique."""
        raise NotImplementedError

    def afficher_historique(self) -> None:
        """TODO : afficher les anciennes versions enregistrées."""
        raise NotImplementedError


class JournalisationMixin:
    def journaliser(self, action: str) -> None:
        """TODO : afficher l’action avec datetime.datetime.now()."""
        raise NotImplementedError


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre: str, description: str) -> None:
        """TODO : initialiser les attributs, valider et journaliser la création."""
        self.titre = titre
        self.description = description
        self.date_creation = datetime.datetime.now()
        raise NotImplementedError

    def mettre_a_jour(self, description: str) -> None:
        """TODO : enregistrer l’ancienne description, modifier et journaliser."""
        raise NotImplementedError
