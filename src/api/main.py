"""Private classification API for an exported scikit-learn pipeline."""

import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator


@asynccontextmanager
async def lifespan(app: FastAPI):
  # Load the trusted local artifact once when the server starts.
  path = Path(os.environ.get("AGENTGUARD_MODEL", "artifacts/model/model.joblib"))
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
  return ClassificationResponse(label=label, model_version="provisional", catalog_version="clinc150-76")
