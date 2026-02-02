.PHONY: setup lint test report clean notebook

setup:
	python -m pip install -r requirements.txt

lint:
	python -m ruff check .

test:
	python -c "import pathlib, sys, importlib; p=pathlib.Path('tests'); tests=list(p.glob('test_*.py')) if p.exists() else []; print('No hay tests.') if not tests else None; sys.exit(0) if not tests else sys.exit(importlib.import_module('pytest').main(['-q']))"

notebook:
	python -m jupyter lab

report:
	python -m scripts.build_report

clean:
	python -c "import shutil; [shutil.rmtree(p, ignore_errors=True) for p in ['.venv','.ruff_cache','.pytest_cache']]"
