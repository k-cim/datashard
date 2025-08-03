# === File: json_io.py
# Module: CoreNest
# Date: 2025-08-03 12:18:00 UTC+2
# Description: Gestion de lecture/écriture JSON
# Author: K-Cim

import json
import os
import sys

DEBUG_JSON_IO = True

# === Load JSON File ===
def load_json(filepath):
    if not os.path.exists(filepath):
        print(f"[ERROR] Fichier introuvable : {filepath}")
        sys.exit(1)

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if DEBUG_JSON_IO:
            print(f"[LOAD] {filepath} chargé avec succès.")
        return data
    except json.JSONDecodeError as e:
        print(f"[ERROR] JSON mal formé : ligne {e.lineno} colonne {e.colno} — {e.msg}")
        sys.exit(1)

# === Save JSON File ===
def save_json(filepath, data):
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        if DEBUG_JSON_IO:
            print(f"[SAVE] {filepath} sauvegardé avec succès.")
    except Exception as e:
        print(f"[ERROR] Erreur lors de la sauvegarde : {e}")
        sys.exit(1)

# === End of File ===

