---
name: demarrer
description: Démarrer un projet avec l'équipe. Demande s'il s'agit d'un projet d'ampleur, choisit les agents utiles et installe la structure (CLAUDE.md du chef, réglages, garde-fous). À utiliser au début de tout nouveau projet, ou sur un dépôt sans CLAUDE.md d'équipe.
argument-hint: <nom ou idée du projet>
---
Projet : **$ARGUMENTS**

## 1. Questions (une seule fois, en puces)
- Projet d'ampleur (plusieurs étapes, à faire évoluer, peut-être commercialisé) ou petit projet (outil ponctuel, script, essai) ?
- Type : appli web / mobile, site, outil, automatisation, autre.
- Existant à reprendre ? Données réelles à conserver ?
- Où c'est publié (branche de publication, hébergeur) ?

## 2. Proposer l'équipe
- **Petit projet** : chef + `developpeur` + `testeur`. Pas de « Let's go » par étape, seulement avant de publier.
- **Projet d'ampleur** : chef + `produit` + `ux-ui` + `architecte` + `developpeur` + `testeur` + `relecteur`. Retire `ux-ui` s'il n'y a pas d'écran.
- Au lancement commercial seulement : `marketing`, `juridique` (à créer alors via `/equipe:lecon`).
Présente l'équipe en puces, attends « Let's go ».

## 3. Installer (après « Let's go »)
1. `CLAUDE.md` du projet, à partir de `modeles/CLAUDE-projet.md` du plugin (`find ~/.claude -path '*equipe*/modeles/CLAUDE-projet.md' | head -1`) : remplir les champs, garder seulement les agents retenus.
2. `.claude/settings.json` : activer le plugin `equipe` (bloc ci-dessous) + autoriser les commandes sans risque du projet (tests, vérification de syntaxe, git en lecture).
3. `.claude/equipe.json` : `{"branches_protegees": ["main"]}` (+ la branche de publication si différente).
4. Commit sur la branche de travail, puis compte rendu en puces.

```json
{
  "extraKnownMarketplaces": {
    "equipe": { "source": { "source": "github", "repo": "Henri3929/equipe" } }
  },
  "enabledPlugins": { "equipe@equipe": true }
}
```
