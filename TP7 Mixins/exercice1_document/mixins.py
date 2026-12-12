from datetime import datetime
import json


class Horodatable:
    def horodatage(self) -> str:
        horodatage = datetime.now().isoformat(sep=" ", timespec="microseconds")
        print(f"[LOG] Action à {horodatage}")
        return horodatage


class Validable:
    def valider(self) -> None:
        if not getattr(self, "titre", None) or not self.titre.strip():
            raise ValueError("Titre manquant.")
        if not getattr(self, "contenu", None) or not self.contenu.strip():
            raise ValueError("Contenu manquant.")
        print("Validation OK")


class SerializableMixin:
    def to_json(self) -> str:
        donnees = {
            nom: valeur
            for nom, valeur in vars(self).items()
            if not nom.startswith("_") and nom != "historique"
        }
        return json.dumps(donnees, ensure_ascii=False)


class Historisable:
    def initialiser_historique(self) -> None:
        self.historique: list[dict[str, str]] = []

    def enregistrer_action(self, action: str) -> None:
        self.historique.append(
            {"date": datetime.now().isoformat(sep=" ", timespec="microseconds"), "action": action}
        )
