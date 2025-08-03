# === File: paths_widget.py
# Module: UI
# Date: 2025-08-03 12:46:16 UTC+2
# Description: Onglet Chemins (paths) pour la configuration DataShard
# Author: K-Cim

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

class PathsWidget(Gtk.Box):
    def __init__(self, entries):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.entries = entries
        self.build_ui()

    def build_ui(self):
        grid = Gtk.Grid(column_spacing=12, row_spacing=6)

        # Répertoire de base
        label_desc = Gtk.Label(label="Répertoire principal des fichiers générés", xalign=0)
        grid.attach(label_desc, 0, 0, 3, 1)

        label_key = Gtk.Label(label="base_path", xalign=0)
        entry = Gtk.Entry()
        self.entries['base_path'] = entry
        button_select = Gtk.Button(label="Sélectionner")

        grid.attach(label_key, 0, 1, 1, 1)
        grid.attach(entry, 1, 1, 1, 1)
        grid.attach(button_select, 2, 1, 1, 1)

        self.append(grid)

# === End of File ===

