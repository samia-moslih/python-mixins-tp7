from datetime import datetime
import json


class Serializable:
    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False)

    def to_dict(self) -> dict:
        raise NotImplementedError("La classe métier doit définir to_dict().")

    @classmethod
    def from_json(cls, json_str: str):
        donnees = json.loads(json_str)
        if not isinstance(donnees, dict):
            raise ValueError("Le JSON doit contenir un objet.")
        return cls(**donnees)


class Historisable:
    def initialiser_historique(self) -> None:
        self.historique: list[dict] = []

    def enregistrer_etat(self) -> None:
        self.historique.append(
            {
                "date": datetime.now().isoformat(sep=" ", timespec="microseconds"),
                "etat": self.to_dict(),
            }
        )


class Journalisable:
    def journaliser(self, message: str) -> None:
        horodatage = datetime.now().isoformat(sep=" ", timespec="microseconds")
        print(f"[Journal] {horodatage}: {message}")
