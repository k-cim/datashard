# === File: cleaner_widget.py
# Module: UI
# Date: 2025-08-03 12:48:32 UTC+2
# Description: Onglet Nettoyage pour la configuration DataShard
# Author: K-Cim

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

class CleanerWidget(Gtk.Box):
    def __init__(self, entries):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        self.entries = entries
        self.build_ui()

    def build_ui(self):
        grid = Gtk.Grid(column_spacing=12, row_spacing=6)

        # Exemple de champ : Remove Ads
        label_desc = Gtk.Label(label="Supprimer les publicités des pages HTML", xalign=0)
        grid.attach(label_desc, 0, 0, 2, 1)

        label_key = Gtk.Label(label="cleaner.html_cleaner.remove_ads", xalign=0)
        check = Gtk.CheckButton()
        self.entries['cleaner.html_cleaner.remove_ads'] = check

        grid.attach(label_key, 0, 1, 1, 1)
        grid.attach(check, 1, 1, 1, 1)

        self.append(grid)

# === End of File ===

