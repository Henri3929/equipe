# Dépôt equipe : règles pour Claude

Ce dépôt est le plugin `equipe` : agents et commandes communs à tous les projets d'Henri. Réponses ultra courtes, en puces.

- Modifier un agent = changer le comportement dans TOUS les projets : modifications petites, ciblées, validées par Henri (« OK »).
- Leçons : format de `skills/lecon/SKILL.md`. Une leçon qui contredit une ancienne la remplace.
- Garder les agents génériques : ce qui est propre à un projet va dans le `CLAUDE.md` du projet.
- **Dépôt public** : jamais de nom de client, donnée perso, adresse, mot de passe ni clé. Le propre à un projet reste dans le projet.
- Agents courts : chaque ligne coûte des tokens à chaque appel. Fondre les leçons répétées dans les « Principes ».
- Après modification : `claude plugin validate .`, puis commit clair et push sur `main`.
