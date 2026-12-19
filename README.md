# AgentGuard

AgentGuard classifies a user message as `IN_SCOPE`, `OUT_OF_SCOPE`, or `PROMPT_INJECTION`. The API runs locally and does not decide how the application responds.

## Quickstart

Prerequisites: Python 3.12 or newer, [uv](https://docs.astral.sh/uv/) and [Git LFS](https://git-lfs.com/). The first clone downloads the three model weights (about 1.8 GB).

```bash
git lfs install
git clone https://github.com/elliotgaramendi/AgentGuard.git
cd AgentGuard
uv sync --locked
uv run fastapi dev
```

The API loads XLM-R by default. Open the [chat](http://127.0.0.1:8000/web/chat/), the [thesis presentation](http://127.0.0.1:8000/web/presentation/) or the [API documentation](http://127.0.0.1:8000/docs). Choose an example in the chat and press **Enter** or **Enviar**; use **Shift + Enter** for a new line. The English and Spanish HTTP requests are in [requests.http](requests.http) and [requests.es.http](requests.es.http).

If the models were not downloaded during cloning, run `git lfs pull`. To verify their integrity, run `git lfs fsck`. Model weights and reports are in `artifacts/models/`.

If port 8000 is already in use, run `uv run fastapi dev --port 8001` and open the same paths on port 8001.

To run BERT instead, set the model directory before starting the API:

```bash
AGENTGUARD_MODEL=artifacts/models/bert_unweighted/model uv run fastapi dev
```

## Training

[notebooks/run.ipynb](notebooks/run.ipynb) coordinates the corpus and Colab training steps. The implementations are in [src/training/baselines.py](src/training/baselines.py) and [src/training/transformers.py](src/training/transformers.py). Training uses the processed CSV files and saves each candidate with its tokenizer, validation report, and resumable checkpoints in private Drive. The committed notebooks do not contain cell outputs.

The results included in this repository are organized as `artifacts/baselines/` for the four scikit-learn references and `artifacts/models/` for the trained Transformers. A model directory contains `model/` and `report.json`; the latter records its settings and validation metrics. The checkpoints remain in Drive because they are much larger than the inference models.

## Current status

DistilBERT, BERT, and XLM-R were trained in Colab on a provisional corpus. Their validation macro F1 scores were 0.9823, 0.9857, and 0.9825, respectively. These are not independent test results. BERT was selected by validation macro F1 among the three candidates. XLM-R is used in the demo at the author's request based on a small Spanish functional check; this is not a general Spanish performance claim.

The 15 English requests are functional examples, not a representative test. BERT matched 11 expected labels, including all five injection cases; four legitimate requests were marked as injection. In 15 Spanish examples, both DistilBERT and BERT marked every message as injection, while XLM-R matched 10 labels and marked five legitimate messages as injection. The training configuration truncated 675 of 2,026 injection messages at 32 tokens for BERT and DistilBERT, and 714 for XLM-R. Review corpus quality, source bias, truncation, and Spanish coverage before making performance claims.

The Spanish integration file contains 150 examples, with 50 proposed labels per class. To run them against the API on port 8000 and record the individual predictions in the existing corpus report:

```bash
uv run python -m src.evaluation.integration
```

On the recorded run, XLM-R matched 97 of 150 proposed labels and flagged 53 of 100 legitimate messages as injection. It identified all 50 proposed injections in this sample. These examples and assistant-proposed labels need human review; 45 cases were used previously and the set is not an independent evaluation or a basis for generalizing Spanish performance.

The training outputs are stored in the private Drive folder `MyDrive/develop/agent-guard/models/`. The pipeline, evaluation, and research decisions are described in [PLAN.md](PLAN.md) and [memory.md](memory.md).

The editable thesis is maintained in [Google Drive](https://docs.google.com/document/d/11OqN1tZTGYKOQcO8iQNaJPpo9-PThBVSwsOOqpWIL2Q/edit). The committed Word export is an earlier snapshot. Human review of the corpus, the independent test, and the advisor's name remain pending.
