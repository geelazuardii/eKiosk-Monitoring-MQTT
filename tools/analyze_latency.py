"""Hitung ringkasan latensi dari data/latensi.csv."""
import csv
from pathlib import Path
from statistics import mean, median

path = Path(__file__).resolve().parent.parent / "data" / "latensi.csv"
with path.open(newline="") as f:
    x = [float(r["latensi_ms"]) for r in csv.DictReader(f)]

print(f"Sampel     : {len(x)}")
print(f"Rata-rata  : {mean(x):.2f} ms")
print(f"Median     : {median(x):.2f} ms")
print(f"Min / Maks : {min(x):.2f} / {max(x):.2f} ms")
print(f"< 200 ms   : {sum(v < 200 for v in x)}")
print(f"200-600 ms : {sum(200 <= v <= 600 for v in x)}")
print(f"> 800 ms   : {sum(v > 800 for v in x)}")
