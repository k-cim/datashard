# === File: layout_manager.py
# Module: UI
# Date: 2025-08-03 12:44:54 UTC+2
# Description: Gestion des Layouts (Tabs, Boxes, Frames) pour l'interface DataShard
# Author: K-Cim

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

class LayoutManager(Gtk.Box):
    def __init__(self, paths_widget, behavior_widget, cleaner_widget, buttons_widget):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)

        # Notebook Tabs
        self.tabs = Gtk.Notebook()
        self.tabs.append_page(paths_widget, Gtk.Label(label="Chemins"))
        self.tabs.append_page(behavior_widget, Gtk.Label(label="Comportement"))
        self.tabs.append_page(cleaner_widget, Gtk.Label(label="Nettoyage"))
        self.append(self.tabs)

        # Buttons (save/reload/cancel)
        self.append(buttons_widget)

# === End of File ===

