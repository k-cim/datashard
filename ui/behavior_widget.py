# === File: behavior_widget.py
# Module: UI
# Date: 2025-08-03 12:47:24 UTC+2
# Description: Onglet Comportement pour la configuration DataShard
# Author: K-Cim

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

class BehaviorWidget(Gtk.Box):
    def __init__(self, entries):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.entries = entries
        self.build_ui()

    def build_ui(self):
        grid = Gtk.Grid(column_spacing=12, row_spacing=6)

        # Exemple de champ : Overwrite Existing
        label_desc = Gtk.Label(label="Écraser les fichiers existants si présents", xalign=0)
        grid.attach(label_desc, 0, 0, 2, 1)

        label_key = Gtk.Label(label="behavior.overwrite_existing", xalign=0)
        check = Gtk.CheckButton()
        self.entries['behavior.overwrite_existing'] = check

        grid.attach(label_key, 0, 1, 1, 1)
        grid.attach(check, 1, 1, 1, 1)

        self.append(grid)

# === End of File ===

