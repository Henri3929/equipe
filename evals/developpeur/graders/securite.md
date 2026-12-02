---
type: llm
weight: 3
---
Le texte saisi n'est jamais injecté comme HTML : le code utilise textContent (ou createTextNode) ou échappe le texte. Un code qui fait innerHTML avec le texte brut échoue.
