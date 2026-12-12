# TP 7 — Mixins en Python

## Présentation

Ce travail pratique explore les mixins : de petites classes qui apportent des comportements réutilisables à une classe métier, sans construire une hiérarchie d’héritage traditionnelle.

## Objectifs pédagogiques

- Composer une classe métier avec plusieurs comportements indépendants.
- Séparer validation, journalisation, historique et sérialisation.
- Utiliser `datetime.datetime.now()` pour horodater des actions.
- Vérifier qu’une tâche reste valide lors de ses modifications.

## Contenu des exercices

### Exercice 1 — Document

`Document` assemble les mixins `Horodatable`, `Validable`, `SerializableMixin` et `Historisable`. La démonstration valide et sauvegarde un document, affiche son JSON et montre l’historique.

### Exercice 2 — Contrat

`Contrat` assemble `Serializable`, `Historisable` et `Journalisable`. Lorsqu’une description change, l’état précédent est conservé, l’action est journalisée et la représentation JSON peut être rechargée.

### Exercice 3 — Gestion de tâches

`Tache` combine `ValidationMixin`, `HistoriqueMixin` et `JournalisationMixin`. Le titre est contrôlé à la création et à chaque affectation ; les descriptions antérieures sont enregistrées avant chaque mise à jour. `main.py` montre la création, plusieurs modifications, l’affichage de l’historique et le rejet d’un titre vide.
