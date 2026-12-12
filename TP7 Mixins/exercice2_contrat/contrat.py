from mixins import Historisable, Journalisable, Serializable


class Contrat(Serializable, Historisable, Journalisable):
    def __init__(self, id: int, description: str) -> None:
        if not isinstance(id, int) or isinstance(id, bool) or id <= 0:
            raise ValueError("L’identifiant doit être un entier positif.")
        if not isinstance(description, str) or not description.strip():
            raise ValueError("La description ne peut pas être vide.")
        self.id = id
        self.description = description
        self.initialiser_historique()

    def to_dict(self) -> dict[str, int | str]:
        return {"id": self.id, "description": self.description}

    def modifier(self, nouvelle_description: str) -> None:
        if not isinstance(nouvelle_description, str) or not nouvelle_description.strip():
            raise ValueError("La nouvelle description ne peut pas être vide.")
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_description
