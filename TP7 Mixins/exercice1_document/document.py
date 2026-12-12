from mixins import Historisable, Horodatable, SerializableMixin, Validable


class Document(Horodatable, Validable, SerializableMixin, Historisable):
    def __init__(self, titre: str, contenu: str) -> None:
        self.titre = titre
        self.contenu = contenu
        self.initialiser_historique()

    def sauvegarder(self) -> None:
        self.valider()
        date_action = self.horodatage()
        self.enregistrer_action(f"Sauvegarde de '{self.titre}'")
        print(f"Document '{self.titre}' sauvegardé ({date_action}).")
