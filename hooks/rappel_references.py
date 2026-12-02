#!/usr/bin/env python3
"""Au démarrage d'une conversation : rappelle à Henri de donner les références de base
tant que des fichiers references/<agent>.md sont encore vides (aucun lien).
Se tait tout seul quand chaque agent a au moins une référence."""
import glob
import json
import os
import re

racine = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
vides = []
for f in sorted(glob.glob(os.path.join(racine, "references", "*.md"))):
    if not re.search(r"^- \S*https?://", open(f, encoding="utf-8").read(), re.M):
        vides.append(os.path.basename(f)[:-3])
if vides:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "SessionStart",
        "additionalContext": (
            "Rappel pour Henri (une seule ligne, à la fin de ta première réponse, avec la ligne 👥) : "
            "« 📚 Références de base à donner pour : " + ", ".join(vides) +
            " (sites, applis, exemples) → `/equipe:lecon` ». "
            "Ce rappel disparaît tout seul quand chaque agent a au moins une référence."
        ),
    }}, ensure_ascii=False))
