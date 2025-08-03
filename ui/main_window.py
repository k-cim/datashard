# === File: main_window.py
# Module: UI
# Date: 2025-08-03 12:44:00 UTC+2
# Description: Fenêtre principale GTK pour l'interface DataShard
# Author: K-Cim

import gi
from gridkeep.config_editor import ConfigEditor
from corenest.json_io import load_json


gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

class MainWindow(Gtk.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app)
        self.set_title("DataShard UI")
        self.set_default_size(900, 700)

        config_path = "../configs/config.json"
        log_path = "../logs/datashard_log.txt"

        self.editor = ConfigEditor(config_path, log_path)
        self.set_child(self.editor)

class DataShardApp(Gtk.Application):
    def __init__(self):
        super().__init__()

    def do_activate(self):
        win = MainWindow(self)
        win.present()

if __name__ == "__main__":
    app = DataShardApp()
    app.run()

# === End of File ===

