# === File: html_cleaner.py
# Module: ClearNest
# Date: 2025-08-03 12:41:50 UTC+2
# Description: Nettoyage HTML (publicités, trackers, scripts inutiles)
# Author: K-Cim

from bs4 import BeautifulSoup

DEBUG_HTML_CLEANER = True

class HTMLCleaner:
    def __init__(self, html_content):
        self.soup = BeautifulSoup(html_content, 'html.parser')

    def remove_ads(self):
        ads = self.soup.find_all(class_=lambda c: c and 'ad' in c.lower())
        for tag in ads:
            tag.decompose()
        if DEBUG_HTML_CLEANER:
            print(f"[CLEAN] Publicités supprimées : {len(ads)}")

    def remove_trackers(self):
        trackers = self.soup.find_all('img', src=lambda s: s and 'tracker' in s)
        for tag in trackers:
            tag.decompose()
        if DEBUG_HTML_CLEANER:
            print(f"[CLEAN] Trackers supprimés : {len(trackers)}")

    def remove_scripts(self):
        scripts = self.soup.find_all('script')
        for tag in scripts:
            tag.decompose()
        if DEBUG_HTML_CLEANER:
            print(f"[CLEAN] Scripts supprimés : {len(scripts)}")

    def remove_empty_tags(self):
        empty_tags = self.soup.find_all(lambda tag: tag.name not in ['br', 'img'] and not tag.text.strip() and not tag.contents)
        for tag in empty_tags:
            tag.decompose()
        if DEBUG_HTML_CLEANER:
            print(f"[CLEAN] Balises vides supprimées : {len(empty_tags)}")

    def get_clean_html(self):
        return str(self.soup)

# === End of File ===

