.PHONY: help docs docs-serve docs-check nda

help:
	@echo "make docs        regenerate index pages and build the site (strict)"
	@echo "make docs-serve  regenerate and serve the site at http://127.0.0.1:8000"
	@echo "make docs-check  fail if generated pages are stale (what CI runs)"
	@echo "make nda         run the NDA guard over every tracked file"

docs:
	python3 tools/gen_docs.py && mkdocs build --strict

docs-serve:
	python3 tools/gen_docs.py && mkdocs serve

docs-check:
	python3 tools/gen_docs.py --check && mkdocs build --strict

nda:
	python3 tools/nda_guard.py
