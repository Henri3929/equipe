# Équipe

Agents Claude Code communs à tous les projets d'Henri (plugin `equipe`).

## Équipe
- Chef de projet : la conversation, guidée par le `CLAUDE.md` du projet
- `produit` : quoi faire, quoi couper, critères d'acceptation
- `ux-ui` : maquettes, textes, accessibilité, contrôle du rendu
- `architecte` : choix techniques, structure, données, reprise d'un existant
- `developpeur` : code léger et robuste
- `testeur` : tests, bugs, données réelles
- `relecteur` : qualité, poids, vitesse, sécurité, RGPD
- Plus tard : `marketing`, `juridique` (lancement commercial)

## Commandes
- `/equipe:demarrer <projet>` : projet d'ampleur ou non → équipe → structure
- `/equipe:etape <quoi>` : cadrage → Let's go → code → tests → relecture → compte rendu → Fusionne
- `/equipe:lecon <retour>` : un retour devient une règle écrite (agent, projet ou référence)

## Activer dans un projet
`.claude/settings.json` :
```json
{
  "extraKnownMarketplaces": { "equipe": { "source": { "source": "github", "repo": "Henri3929/equipe" } } },
  "enabledPlugins": { "equipe@equipe": true }
}
```
Branches protégées : `.claude/equipe.json` → `{"branches_protegees": ["main"]}`.

## Amélioration continue
- Leçons : section « Leçons » de chaque agent
- Références : `references/<agent>.md`
- Versions : historique Git (retour arrière possible)
