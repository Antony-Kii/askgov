
.PHONY: test eval db validate intranet verify-links

test:
	python -m pytest -q

db: data/askgov.sqlite

data/askgov.sqlite:
	python scripts/build_database.py

eval: db
	python scripts/verify_eval.py

validate:
	python -m askgov.corpus_validation

intranet:
	python scripts/build_intranet.py

verify-links:
	python scripts/verify_links.py
