.PHONY: corpus check colab

corpus:
	uv run --locked python -m src.data.corpus

check:
	uv run --locked python -m unittest discover -s tests

# Package only the files needed to reproduce the corpus in a private runtime.
colab:
	mkdir -p artifacts
	git archive --format=zip -o artifacts/agentguard.zip HEAD Makefile config.toml pyproject.toml uv.lock src tests notebooks/run.ipynb data/raw/clinc150 data/raw/piguard/train.json docs/laboratories/o8/results/groups.csv
