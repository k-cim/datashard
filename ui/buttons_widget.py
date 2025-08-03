# === File: buttons_widget.py
# Module: UI
# Date: 2025-08-03 12:49:17 UTC+2
# Description: Boutons Sauvegarder / Recharger / Annuler pour DataShard
# Author: K-Cim

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

class ButtonsWidget(Gtk.Box):
    def __init__(self, on_save, on_reload, on_cancel):
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)

        spacer = Gtk.Box()
        spacer.set_hexpand(True)
        self.append(spacer)

        save_button = Gtk.Button(label="💾 Sauvegarder")
        reload_button = Gtk.Button(label="🔁 Recharger")
        cancel_button = Gtk.Button(label="❌ Annuler")

        save_button.connect("clicked", lambda *_: on_save())
        reload_button.connect("clicked", lambda *_: on_reload())
        cancel_button.connect("clicked", lambda *_: on_cancel())

        self.append(save_button)
        self.append(reload_button)
        self.append(cancel_button)

# === End of File ===

