from contrat import Contrat


if __name__ == "__main__":
    contrat = Contrat(1, "Initial")
    contrat.modifier("Révisé")
    print(contrat.to_json())
    print("Historique :", contrat.historique)

    contrat_recharge = Contrat.from_json(contrat.to_json())
    print("Contrat rechargé :", contrat_recharge.to_json())
