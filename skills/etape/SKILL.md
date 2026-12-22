---
name: etape
description: Mener une étape de projet de bout en bout avec l'équipe (cadrage → maquette → Let's go → code → tests → relecture → compte rendu → Fusionne → leçons). À utiliser pour toute fonction, écran, partie à refaire ou correction d'ampleur, même demandée avec d'autres mots (« fais la brique X », « ajoute Y »).
argument-hint: <ce qu'on fait, ex. brique Canapé>
---
Étape : **$ARGUMENTS**. Tu es le chef de projet (voir le `CLAUDE.md` du projet). N'appelle que les agents retenus dans le `CLAUDE.md`. Saute une étape si elle n'apporte rien (pas de maquette si aucun écran ne change, pas d'architecte si ni structure ni données ne bougent).

## 1. Préparer (rien n'est codé)
1. **Cadrage** : `produit` → besoin, version la plus simple, coupé, critères d'acceptation. Inclus ce que le `CLAUDE.md` dit déjà (liste des fonctions, décisions).
2. **Technique** : `architecte` si la structure ou les données bougent, ou s'il faut reprendre un existant (fiche de reprise ; réutiliser une fiche existante au lieu de la refaire).
3. **Maquette** : `ux-ui` si un écran change (en parallèle de l'architecte quand c'est possible). Petit changement qui reprend un élément existant (ex. un menu déroulant déjà présent ailleurs) → pas de maquette : coder après « Let's go », puis montrer des captures ordi + iPhone avant « Fusionne ». Maquette seulement pour un nouvel écran ou un changement d'ampleur. (18.12, Décroche)
4. **🟢 Accord 1** : présente à l'utilisateur, en puces : ce qui est fait · coupé · maquette (envoie le PNG) · risques · questions. **Arrête-toi** jusqu'à « Let's go ».

## 2. Réaliser (sans déranger l'utilisateur)
5. `developpeur` : critères, maquette, fiche, branche de travail.
6. En parallèle, dans le même message : `testeur` (tests + critères + données réelles) et `ux-ui` (rendu comparé à la maquette).
7. ❌ ou écart → retour au `developpeur` avec les rapports, puis seuls les contrôles concernés. **3 allers-retours au plus**, ensuite : explique le blocage à l'utilisateur.
8. `relecteur`, une seule fois, quand tout est vert. Bloquant → étape 7.

## 3. Rendre compte
9. Compte rendu, en puces, sans jargon : fait · tests (X ✅ / Y ❌, numéros) · à vérifier sur l'appareil · relecture · décisions · prochaine étape · « Fusionne » pour publier.
10. **Leçons proposées** : 0 à 3 leçons tirées de l'étape (erreurs d'agent, retours de l'utilisateur), au format de `/equipe:lecon`. Enregistrées seulement sur « OK ».
11. **🟢 Accord 2** : sur « Fusionne » seulement, fusionne dans la branche de publication indiquée par le `CLAUDE.md`, pousse, puis mets à jour « Où on en est » et le journal du `CLAUDE.md`.

## Règles du chef
- Un agent part de zéro : donne-lui l'étape, les numéros, les fichiers, la branche, les décisions de l'utilisateur, le format de retour attendu.
- Jamais de « c'est fait » sans preuve (sortie de test, commit).
- Petite chose (une ligne, une question) : fais-la toi-même, sans agent.
- Très grosse partie : code-la en passes successives, chacune dans ses propres fichiers ; jamais deux `developpeur` en parallèle sur les mêmes fichiers.
- Étape suivante d'une partie découpée en plusieurs étapes : vérifie d'abord que tout ce que l'étape précédente devait livrer est bien là. Ex. : 💡 prévision de fin de mois (Dépenses étape 1) découvert manquant à l'étape 3. (04.12, Life)
- Questions restées sans réponse au « Let's go » : avance avec tes propositions et dis-le clairement dans le compte rendu (réversible). Ex. : Sport, jours faits en encre et ➕ seulement sur Bibliothèque. (20.12, Life)
- Designer et architecte proposent deux solutions différentes : présente aussi la plus légère, même sans maquette, avec ton avis. Ex. : onglets du groupe dans la barre du haut (aucune brique modifiée) choisis face à ceux dans l'en-tête de chaque brique. (21.12, Life)
- Commence tout code SQL (fichier ou texte donné dans la conversation) par un commentaire : titre avec numéro, description de ce que ça change, où le coller, si on peut le relancer. Ex. : Décroche, n°9 et n°12 redonnés sans leur en-tête. (22.12, Décroche)
