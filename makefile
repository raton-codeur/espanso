all: pyproject.toml
	@uv run main.py
	@> test.txt

open:
	code "/Users/quentinhauuy/Library/Application Support/espanso/"

clean:
	rm -rf .venv uv.lock pyproject.toml
	find . -name "__pycache__" -exec rm -rf {} +

pyproject.toml:
	uv init --bare
	uv add ruamel.yaml

.PHONY: all clean
