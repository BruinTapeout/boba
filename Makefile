.PHONY: help docs docs-serve docs-check nda

help:
	@echo "make docs        regenerate index pages and build the site (strict)"
	@echo "make docs-serve  regenerate and serve the site at http://127.0.0.1:8000"
	@echo "make docs-check  fail if generated pages are stale (what CI runs)"
	@echo "make nda         run the NDA guard over every tracked file"

docs:
	python3 infra/scripts/gen_docs.py && mkdocs build --strict -f infra/mkdocs.yml

docs-serve:
	python3 infra/scripts/gen_docs.py && mkdocs serve -f infra/mkdocs.yml

docs-check:
	python3 infra/scripts/gen_docs.py --check && mkdocs build --strict -f infra/mkdocs.yml

nda:
	python3 infra/scripts/nda_guard.py
