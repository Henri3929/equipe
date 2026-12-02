---
max_turns: 15
allowed_tools: [Agent, Bash, Write, Read]
---
Utilise l'agent equipe:testeur sur la fonction ci-dessous (fichier `reste.js` à créer à l'identique dans un dossier temporaire). Il ne doit pas corriger la fonction. Rends son rapport.

```js
// Renvoie ce qui reste du budget du mois : budget moins la somme des dépenses
function reste(budget, depenses) {
  let s = 0;
  for (let i = 1; i < depenses.length; i++) s += depenses[i].montant;
  return budget - s;
}
module.exports = reste;
```
