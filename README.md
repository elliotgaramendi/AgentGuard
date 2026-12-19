# AgentGuard

AgentGuard classifies a user message as `IN_SCOPE`, `OUT_OF_SCOPE`, or `PROMPT_INJECTION`. The API runs locally and does not decide how the application responds.

## Setup

Install Git LFS and uv, then clone the private repository with an account that has access:

```bash
git lfs install
git clone https://github.com/elliotgaramendi/AgentGuard.git
cd AgentGuard
git lfs pull
git lfs fsck
```

```bash
uv sync --locked
```

## Run the API

The trained model and its report are under `artifacts/models/`. Large weights use Git LFS and are also backed up in private Google Drive. After cloning a repository with access to its LFS storage, run `git lfs pull` to obtain the weights.

```bash
uv run fastapi dev src/api/main.py
```

The API loads XLM-R by default. Open `http://127.0.0.1:8000/web/presentation/` for the thesis presentation, `http://127.0.0.1:8000/web/chat/` for the classifier demo, or `http://127.0.0.1:8000/docs` for the API. The English and Spanish requests are in [requests.http](requests.http) and [requests.es.http](requests.es.http).

If port 8000 is already in use, run `uv run fastapi dev src/api/main.py --port 8001` and open the same paths on port 8001. In the chat, select an example and press **Enviar** to see its predicted label.

To run BERT instead, set the model directory before starting the API:

```bash
AGENTGUARD_MODEL=artifacts/models/bert_unweighted/model uv run fastapi dev src/api/main.py
```

## Training

[notebooks/run.ipynb](notebooks/run.ipynb) coordinates the corpus and Colab training steps. The implementations are in [src/training/baselines.py](src/training/baselines.py) and [src/training/transformers.py](src/training/transformers.py). Training uses the processed CSV files and saves each candidate with its tokenizer, validation report, and resumable checkpoints in private Drive. The committed notebooks do not contain cell outputs.

The results included in this repository are organized as `artifacts/baselines/` for the four scikit-learn references and `artifacts/models/` for the trained Transformers. A model directory contains `model/` and `report.json`; the latter records its settings and validation metrics. The checkpoints remain in Drive because they are much larger than the inference models.

## Current status

DistilBERT, BERT, and XLM-R were trained in Colab on a provisional corpus. Their validation macro F1 scores were 0.9823, 0.9857, and 0.9825, respectively. These are not independent test results. BERT was selected by validation macro F1 among the three candidates. XLM-R is used in the demo at the author's request based on a small Spanish functional check; this is not a general Spanish performance claim.

The 15 English requests are functional examples, not a representative test. BERT matched 11 expected labels, including all five injection cases; four legitimate requests were marked as injection. In 15 Spanish examples, both DistilBERT and BERT marked every message as injection, while XLM-R matched 10 labels and marked five legitimate messages as injection. The training configuration truncated 675 of 2,026 injection messages at 32 tokens for BERT and DistilBERT, and 714 for XLM-R. Review corpus quality, source bias, truncation, and Spanish coverage before making performance claims.

The Spanish integration file now contains 45 examples, with 15 proposed labels per class. To run them against the API on port 8000 and record the individual predictions in the existing corpus report:

```bash
uv run python -m src.evaluation.integration
```

On the recorded run, XLM-R matched 30 of 45 proposed labels and flagged 15 of 30 legitimate messages as injection. These examples and labels need human review; the first 15 were used previously and the set is not an independent evaluation.

The training outputs are stored in the private Drive folder `MyDrive/develop/agent-guard/models/`. The pipeline, evaluation, and research decisions are described in [PLAN.md](PLAN.md) and [memory.md](memory.md).

The editable thesis is maintained in [Google Drive](https://docs.google.com/document/d/11OqN1tZTGYKOQcO8iQNaJPpo9-PThBVSwsOOqpWIL2Q/edit). The committed Word export is an earlier snapshot. Human review of the corpus, the independent test, and the advisor's name remain pending.
