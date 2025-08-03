# === File: log_io.py
# Module: CoreNest
# Date: 2025-08-03 12:26:00 UTC+2
# Description: Gestion de lecture/écriture Logs séquentiels
# Author: K-Cim

import os
import sys
import time

DEBUG_LOG_IO = True

# === Append Entry to Log ===
def append_log(filepath, record_id, json_path, old_val, new_val):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
    line = f"{timestamp};{record_id};{filepath};{json_path};{old_val};{new_val}\n"
    try:
        with open(filepath, 'a', encoding='utf-8') as log:
            log.write(line)
        if DEBUG_LOG_IO:
            print(f"[LOG] Ajouté : {line.strip()}")
    except Exception as e:
        print(f"[ERROR] Erreur lors de l'écriture du log : {e}")
        sys.exit(1)

# === Read Log File ===
def read_log(filepath):
    if not os.path.exists(filepath):
        print(f"[ERROR] Fichier log introuvable : {filepath}")
        sys.exit(1)

    entries = []
    try:
        with open(filepath, 'r', encoding='utf-8') as log:
            for line in log:
                parts = line.strip().split(';')
                if len(parts) == 6:
                    entries.append({
                        'timestamp': parts[0],
                        'record_id': int(parts[1]),
                        'file_path': parts[2],
                        'json_path': parts[3],
                        'old_value': parts[4],
                        'new_value': parts[5]
                    })
        if DEBUG_LOG_IO:
            print(f"[LOAD LOG] {len(entries)} entrées chargées depuis {filepath}")
    except Exception as e:
        print(f"[ERROR] Erreur lors de la lecture du log : {e}")
        sys.exit(1)

    return entries

# === End of File ===

