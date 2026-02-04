.PHONY: help install examples test clean web

help:
	@echo "Commandes disponibles:"
	@echo "  make install   - Installer les dépendances Python"
	@echo "  make examples  - Générer tous les exemples"
	@echo "  make test      - Tester avec un exemple simple"
	@echo "  make compile   - Compiler tous les fichiers .tex générés"
	@echo "  make clean     - Nettoyer les fichiers générés"
	@echo "  make web       - Lancer l'interface web"

install:
	pip3 install -r requirements.txt

examples:
	python3 examples.py

test:
	python3 courbe_generator.py

compile:
	@for f in *.tex; do \
		if [ -f "$$f" ]; then \
			echo "Compilation de $$f..."; \
			pdflatex -interaction=nonstopmode $$f > /dev/null 2>&1; \
		fi \
	done
	@echo "✓ Tous les fichiers .tex ont été compilés"

clean:
	rm -f *.tex *.pdf *.aux *.log *.out

web:
	@echo "Ouverture de l'interface web..."
	@open web/index.html || xdg-open web/index.html
