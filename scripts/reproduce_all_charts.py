"""Reproduce all 8 publication-grade figures (260 DPI PNG) with relative paths."""
from pathlib import Path
import subprocess, sys

SCRIPTS = Path(__file__).resolve().parent

for name in ["generate_editorial_charts.py", "generate_statistical_charts.py"]:
    print(f"Running {name}...")
    res = subprocess.run([sys.executable, str(SCRIPTS / name)], check=True)
print("All 8 charts reproduced successfully.")
