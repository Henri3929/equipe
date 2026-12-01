---
name: lecon
description: Amélioration continue de l'équipe. Transforme un retour de l'utilisateur, une erreur d'agent, une analyse ou une référence (site, exemple, article) en règle écrite dans l'agent concerné du dépôt equipe, ou dans le CLAUDE.md du projet. À utiliser dès que l'utilisateur corrige le travail d'un agent, donne une préférence, partage un exemple ou un site de référence.
argument-hint: <le retour, l'exemple ou le lien>
---
Retour à enregistrer : **$ARGUMENTS**

## 1. Classer
- **Propre au projet** (ses écrans, ses données, ses décisions) → `CLAUDE.md` du projet.
- **Valable pour tous les projets** (goût, méthode, erreur type) → l'agent concerné dans le dépôt `Henri3929/equipe`, section « ## Leçons ».
- **Référence** (site, appli, article, exemple à imiter ou à éviter) → `references/<agent>.md` du dépôt `equipe`.

## 2. Rédiger (court)
- Leçon : `- <règle à l'impératif>. Ex. : <cas concret en une ligne>. (<date>, <projet>)`
- Référence : `- <lien> : ce qu'on en retient · ce qu'on évite.` Lis la page avant de l'écrire (web-fetch), ne résume pas de mémoire.
- Une leçon qui contredit une ancienne → remplace l'ancienne, ne les empile pas.
- Une leçon répétée ou devenue évidente → la fondre dans les « Principes » de l'agent et vider la leçon.

## 3. Valider puis enregistrer
- Montre la ou les lignes à l'utilisateur. Enregistre seulement sur « OK ».
- Dépôt `equipe` : s'il n'est pas dans la session, l'ajouter (`add_repo` Henri3929/equipe, accès push), le cloner, modifier, commit `Leçon <agent> : <résumé>`, pousser sur `main`. Les autres projets l'auront à leur prochaine conversation.
- Projet : commit sur la branche de travail, publié avec le prochain « Fusionne ».
