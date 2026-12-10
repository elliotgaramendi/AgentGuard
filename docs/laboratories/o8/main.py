"""Run the Lab 8 baseline experiment from this directory."""
import argparse
from pathlib import Path

from src.train import run

ROOT = Path(__file__).resolve().parent

# Define rutas simples; los argumentos permiten ejecutar una verificación aparte.
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--cache", type=Path, default=ROOT / "data" / "cache")
parser.add_argument("--output", type=Path, default=ROOT / "results" / "reproduced")
parser.add_argument("--save-model", type=Path)
args = parser.parse_args()

# Ejecuta el piloto sin sobrescribir los resultados originales.
run(args.cache, args.output, args.save_model)
print(f"Results saved in: {args.output}")
