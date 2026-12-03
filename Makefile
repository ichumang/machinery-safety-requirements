PY ?= python3

.PHONY: all check docs export test

# check the model, regenerate docs and exports, then run the tests
all:
	$(PY) -m msr all
	$(PY) -m pytest -q

check:
	$(PY) -m msr check

docs:
	$(PY) -m msr docs

export:
	$(PY) -m msr export

test:
	$(PY) -m pytest -q
