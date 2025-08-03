# === File: config_editor.py
# Module: GridKeep
# Date: 2025-08-03 12.43:00 UTC+2
# Description: Gestion des entrées/sorties UI pour les champs de configuration JSON
# Author: K-Cim

import gi
from corenest.json_io import load_json, save_json
from corenest.log_io import append_log

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

class ConfigEditor(Gtk.Box):
    def __init__(self, config_path, log_path):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.config_path = config_path
        self.log_path = log_path
        self.config_data = load_json(self.config_path)
        self.record_id = 1

        # Placeholder Widgets (to be replaced with actual widgets)
        self.entries = {}
        self.build_ui()

    def build_ui(self):
        label = Gtk.Label(label="[UI Placeholder] Champs à définir")
        self.append(label)

    def save_changes(self):
        # Example: Suppose we track 'fields.base_path' Entry
        key_path = 'fields.base_path'
        old_value = self.config_data.get('fields', {}).get('base_path', '')
        new_value = self.entries.get('base_path').get_text() if 'base_path' in self.entries else old_value

        if new_value != old_value:
            append_log(self.log_path, self.record_id, key_path, old_value, new_value)
            if 'fields' not in self.config_data:
                self.config_data['fields'] = {}
            self.config_data['fields']['base_path'] = new_value

        save_json(self.config_path, self.config_data)
        self.record_id += 1

    def reload_config(self):
        self.config_data = load_json(self.config_path)
        # Refresh Entries if necessary

# === End of File ===

