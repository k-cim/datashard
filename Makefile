# === File: Makefile
# Date: 2025-08-03 13:10:00 UTC+2
# Description: Makefile minimaliste pour DataShard
# Author: K-Cim

.PHONY: run clean debug

run:
	@echo "[RUN] Lancement de DataShard..."
	./scripts/runner.sh

clean:
	@echo "[CLEAN] Nettoyage des fichiers temporaires..."
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -type d -exec rm -r {} +

debug:
	@echo "[DEBUG] Variable DEV : $(DEV)"
	@echo "[DEBUG] Projet dans : $(shell pwd)"

# === End of File ===

