# AgentGuard

AgentGuard classifies a user message as `IN_SCOPE`, `OUT_OF_SCOPE`, or `PROMPT_INJECTION`. The API runs locally and does not decide how the application responds.

## Setup

```bash
uv sync --locked
```

## Run the API

The trained model and its report are under `artifacts/models/`. Large weights use Git LFS and are also backed up in private Google Drive. After cloning a repository with access to its LFS storage, run `git lfs pull` to obtain the weights.

```bash
AGENTGUARD_MODEL=artifacts/models/bert_unweighted/model uv run fastapi dev src/api/main.py
```

Open `http://127.0.0.1:8000/docs` or send the English requests in [requests.http](requests.http). If port 8000 is already in use, add `--port 8001` and update `@baseUrl` in the request file. [requests.es.http](requests.es.http) contains Spanish integration examples for a separate XLM-R instance on port 8003.

## Training

[notebooks/run.ipynb](notebooks/run.ipynb) coordinates the corpus and Colab training steps. The implementations are in [src/training/baselines.py](src/training/baselines.py) and [src/training/transformers.py](src/training/transformers.py). Training uses the processed CSV files and saves each candidate with its tokenizer, validation report, and resumable checkpoints in private Drive. The committed notebooks do not contain cell outputs.

The results included in this repository are organized as `artifacts/baselines/` for the four scikit-learn references and `artifacts/models/` for the trained Transformers. A model directory contains `model/` and `report.json`; the latter records its settings and validation metrics. The checkpoints remain in Drive because they are much larger than the inference models.

## Current status

DistilBERT, BERT, and XLM-R were trained in Colab on a provisional corpus. Their validation macro F1 scores were 0.9823, 0.9857, and 0.9825, respectively. These are not independent test results. BERT was selected by validation macro F1 among the three candidates.

The 15 English requests are functional examples, not a representative test. BERT matched 11 expected labels, including all five injection cases; four legitimate requests were marked as injection. In 15 Spanish examples, both DistilBERT and BERT marked every message as injection, while XLM-R matched 10 labels and marked five legitimate messages as injection. The training configuration truncated 675 of 2,026 injection messages at 32 tokens for BERT and DistilBERT, and 714 for XLM-R. Review corpus quality, source bias, truncation, and Spanish coverage before making performance claims.

The training outputs are stored in the private Drive folder `MyDrive/develop/agent-guard/models/`. The pipeline, evaluation, and research decisions are described in [PLAN.md](PLAN.md) and [memory.md](memory.md).
