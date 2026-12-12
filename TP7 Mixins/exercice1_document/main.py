from document import Document


if __name__ == "__main__":
    document = Document("Rapport", "Contenu important")
    document.sauvegarder()
    print("JSON :", document.to_json())
    print("Historique :", document.historique)
