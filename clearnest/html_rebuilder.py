# === File: html_rebuilder.py
# Module: ClearNest
# Date: 2025-08-03 12:42:19 UTC+2
# Description: Reconstruction de page HTML statique après nettoyage
# Author: K-Cim

from bs4 import BeautifulSoup

DEBUG_HTML_REBUILDER = True

class HTMLRebuilder:
    def __init__(self, cleaned_html):
        self.soup = BeautifulSoup(cleaned_html, 'html.parser')

    def normalize_structure(self):
        # Réorganiser head/meta si nécessaire
        if self.soup.head:
            self.soup.head.insert(0, self.soup.new_tag('meta', charset='utf-8'))
            if DEBUG_HTML_REBUILDER:
                print("[REBUILD] Meta charset ajouté.")

    def ensure_base_structure(self):
        if not self.soup.html:
            html_tag = self.soup.new_tag('html')
            html_tag.append(self.soup)
            self.soup = html_tag
            if DEBUG_HTML_REBUILDER:
                print("[REBUILD] Tag <html> ajouté.")

        if not self.soup.head:
            self.soup.insert(0, self.soup.new_tag('head'))
            if DEBUG_HTML_REBUILDER:
                print("[REBUILD] Tag <head> ajouté.")

        if not self.soup.body:
            self.soup.append(self.soup.new_tag('body'))
            if DEBUG_HTML_REBUILDER:
                print("[REBUILD] Tag <body> ajouté.")

    def get_rebuilt_html(self):
        return str(self.soup)

# === End of File ===

