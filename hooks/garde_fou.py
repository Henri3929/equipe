#!/usr/bin/env python3
"""Garde-fous de l'équipe, appliqués avant chaque commande ou écriture de fichier, dans tous les projets.

1. Pousser sur une branche protégée (= publier) : confirmation demandée à l'utilisateur.
   Forcer (--force) dessus : refusé. Branches protégées : `.claude/equipe.json` du projet
   ({"branches_protegees": [...]}), sinon main et master.
2. SQL destructif (DROP, DELETE FROM, TRUNCATE, RENAME) dans un fichier .sql : refusé.
"""
import json
import os
import re
import sys



def protegees():
    try:
        with open(os.path.join(os.environ.get("CLAUDE_PROJECT_DIR", "."), ".claude", "equipe.json")) as f:
            noms = json.load(f).get("branches_protegees") or []
    except Exception:
        noms = []
    noms = noms or ["main", "master"]
    return r"(?<![\w/-])(" + "|".join(re.escape(n) for n in noms) + r")(?![\w/-])"

SQL_DANGER = re.compile(r"\b(DROP\s+(TABLE|COLUMN|FUNCTION|SCHEMA|POLICY|TRIGGER|VIEW|INDEX)|DELETE\s+FROM|TRUNCATE|RENAME\s+(TO|COLUMN))\b", re.I)


def reponse(decision, raison):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": raison,
    }}))
    sys.exit(0)


def main():
    try:
        ev = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    outil = ev.get("tool_name", "")
    entree = ev.get("tool_input", {}) or {}

    if outil == "Bash":
        cmd = entree.get("command", "")
        for morceau in re.split(r"&&|\|\||;|\n", cmd):
            if re.search(r"\bgit\s+push\b", morceau) and re.search(protegees(), morceau.split("push", 1)[1]):
                if re.search(r"(\s-f\b|--force)", morceau):
                    reponse("deny", "Interdit : forcer la publication sur une branche protégée.")
                reponse("ask", "Publication sur une branche protégée : seulement si l'utilisateur a écrit « Fusionne ».")
        if ".sql" in cmd and re.search(r"(>|\btee\b|sed\s+-i)", cmd) and SQL_DANGER.search(cmd):
            reponse("deny", "Interdit : SQL destructif (Supabase : seulement des ajouts, règle 3).")

    if outil in ("Write", "Edit", "MultiEdit"):
        chemin = entree.get("file_path", "")
        if chemin.endswith(".sql"):
            texte = entree.get("content", "") + entree.get("new_string", "")
            texte += "".join(e.get("new_string", "") for e in entree.get("edits", []) or [])
            if SQL_DANGER.search(texte):
                reponse("deny", "Interdit : SQL destructif (Supabase : seulement des ajouts, règle 3). Demande l'accord écrit de l'utilisateur.")

    sys.exit(0)


if __name__ == "__main__":
    main()
