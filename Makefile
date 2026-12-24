.PHONY: help docs docs-serve docs-check nda lint hooks

help:
	@echo "make docs        regenerate index pages and build the site (strict)"
	@echo "make docs-serve  regenerate and serve the site at http://127.0.0.1:8000"
	@echo "make docs-check  fail if generated pages are stale (what CI runs)"
	@echo "make nda         run the NDA guard over every tracked file"
	@echo "make hooks       block commits with PDK data in this clone (run once)"
	@echo "make lint        repo hygiene, then lint all RTL with Verilator 5.020 (what CI runs)"

docs:
	python3 infra/scripts/gen_docs.py && mkdocs build --strict -f infra/mkdocs.yml

docs-serve:
	python3 infra/scripts/gen_docs.py && mkdocs serve -f infra/mkdocs.yml

docs-check:
	python3 infra/scripts/gen_docs.py --check && mkdocs build --strict -f infra/mkdocs.yml

nda:
	python3 infra/scripts/nda_guard.py

lint:
	python3 infra/scripts/hygiene.py
	python3 infra/scripts/lint.py

hooks:
	git config core.hooksPath infra/hooks
	@echo "NDA pre-commit hook installed for this clone"
