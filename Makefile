
.PHONY: test eval db

test:
	python -m pytest -q

db: data/askgov.sqlite

data/askgov.sqlite:
	python scripts/build_database.py

eval: db
	python scripts/verify_eval.py
