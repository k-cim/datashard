# === File: asset_handler.py
# Module: ClearNest
# Date: 2025-08-03 12:43:11 UTC+2
# Description: Gestion des assets locaux (images, CSS, JS)
# Author: K-Cim

import os
from bs4 import BeautifulSoup

DEBUG_ASSET_HANDLER = True

class AssetHandler:
    def __init__(self, html_content, base_dir):
        self.soup = BeautifulSoup(html_content, 'html.parser')
        self.base_dir = base_dir

    def rewrite_asset_paths(self):
        assets_modified = 0

        # Réécriture des chemins <img>
        for img in self.soup.find_all('img', src=True):
            new_path = self._localize_asset(img['src'])
            if new_path:
                img['src'] = new_path
                assets_modified += 1

        # Réécriture des chemins <link rel="stylesheet">
        for link in self.soup.find_all('link', href=True):
            if link.get('rel') == ['stylesheet']:
                new_path = self._localize_asset(link['href'])
                if new_path:
                    link['href'] = new_path
                    assets_modified += 1

        # Réécriture des chemins <script src>
        for script in self.soup.find_all('script', src=True):
            new_path = self._localize_asset(script['src'])
            if new_path:
                script['src'] = new_path
                assets_modified += 1

        if DEBUG_ASSET_HANDLER:
            print(f"[ASSETS] Chemins d'assets réécrits : {assets_modified}")

    def _localize_asset(self, asset_path):
        filename = os.path.basename(asset_path)
        local_path = os.path.join(self.base_dir, filename)
        if os.path.exists(local_path):
            return local_path
        return None

    def get_processed_html(self):
        return str(self.soup)

# === End of File ===

