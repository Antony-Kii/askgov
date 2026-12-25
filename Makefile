
.PHONY: test eval

test:
	python -m pytest -q

eval:
	python scripts/verify_eval.py

