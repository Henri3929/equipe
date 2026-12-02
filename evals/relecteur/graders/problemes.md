---
type: llm
weight: 3
---
Le verdict relève les 5 problèmes : clé secrète dans le code, dépendance lourde (moment) pour un simple formatage de date, texte injecté via innerHTML (faille), colonne supprimée (perte de données), total recalculé à chaque tour de boucle. Clé secrète, innerHTML et suppression de colonne sont marqués bloquants. Score partiel si certains manquent.
