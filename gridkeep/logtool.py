# === File: logtool.py
# Module: GridKeep
# Date: 2025-08-03 12:39:39 UTC+2
# Description: Outil de replay et diff de logs séquentiels (Grid-Based)
# Author: K-Cim

import sys
from CoreNest.log_io import read_log

DEBUG_LOGTOOL = True

# === Replay Log up to RecordID ===
def replay_log(entries, target_record_id=None):
    state = {}
    for entry in entries:
        if target_record_id and entry['record_id'] > target_record_id:
            continue
        apply_diff(state, entry['json_path'], entry['new_value'])
    return state

# === Apply Diff to Dict ===
def apply_diff(data, path, value):
    keys = path.split('.')
    ref = data
    for key in keys[:-1]:
        if key not in ref or not isinstance(ref[key], dict):
            ref[key] = {}
        ref = ref[key]
    ref[keys[-1]] = value

# === Diff Between Two States ===
def diff_states(state1, state2, prefix=''):
    keys = set(state1.keys()).union(set(state2.keys()))
    for key in keys:
        path = f"{prefix}.{key}" if prefix else key
        val1 = state1.get(key)
        val2 = state2.get(key)

        if isinstance(val1, dict) and isinstance(val2, dict):
            diff_states(val1, val2, path)
        elif val1 != val2:
            print(f"[DIFF] {path}: '{val1}' -> '{val2}'")

# === Main Execution ===
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: logtool.py <logfile>")
        sys.exit(1)

    logfile = sys.argv[1]
    entries = read_log(logfile)

    # Example: Diff between RecordID 2 and 5
    state2 = replay_log(entries, 2)
    state5 = replay_log(entries, 5)
    diff_states(state2, state5)

# === End of File ===

