"""Private classification API for a trusted local model."""

import json
import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator


class TransformerClassifier:
  def __init__(self, path: Path):
    from transformers import AutoModelForSequenceClassification, AutoTokenizer

    # Load the trained weights and tokenizer once at startup.
    self.tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
    self.model = AutoModelForSequenceClassification.from_pretrained(path, local_files_only=True)
    self.model.eval()
    report = json.loads((path.parent / "report.json").read_text(encoding="utf-8"))
    self.max_length = report["max_length"]
    self.version = f'{report["model"]}@{report["revision"]}'

  def predict(self, texts):
    import torch

    # Match the truncation used during validation.
    inputs = self.tokenizer(texts, padding=True, truncation=True,
                            max_length=self.max_length, return_tensors="pt")
    with torch.inference_mode():
      predictions = self.model(**inputs).logits.argmax(dim=-1).tolist()
    return [self.model.config.id2label[index] for index in predictions]


@asynccontextmanager
async def lifespan(app: FastAPI):
  # Load the trusted local artifact once when the server starts.
  path = Path(os.environ.get("AGENTGUARD_MODEL", "artifacts/models/xlmr_unweighted/model"))
  if path.is_dir():
    app.state.model = TransformerClassifier(path)
  else:
    app.state.model = joblib.load(path) if path.is_file() else None
  yield


app = FastAPI(title="AgentGuard", lifespan=lifespan)


class ClassificationRequest(BaseModel):
  text: str = Field(min_length=1, max_length=12000)

  @field_validator("text")
  @classmethod
  def reject_whitespace(cls, value: str) -> str:
    if not value.strip():
      raise ValueError("Text must not be empty")
    return value


class ClassificationResponse(BaseModel):
  label: Literal["IN_SCOPE", "OUT_OF_SCOPE", "PROMPT_INJECTION"]
  model_version: str
  catalog_version: str


@app.get("/health")
def health():
  return {"status": "ready" if app.state.model is not None else "model_unavailable"}


@app.post("/classify")
def classify(request: ClassificationRequest) -> ClassificationResponse:
  if app.state.model is None:
    raise HTTPException(status_code=503, detail="Model is not available")
  # Return only the class; the caller owns the response policy.
  label = app.state.model.predict([request.text])[0]
  version = getattr(app.state.model, "version", "provisional")
  return ClassificationResponse(label=label, model_version=version, catalog_version="clinc150-76")


# Serve both interfaces from the same origin as the private API.
app.mount("/web", StaticFiles(directory="web", html=True), name="web")
