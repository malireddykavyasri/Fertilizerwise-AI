"""Creates a SYNTHETIC teaching dataset from simple agronomy rules (not field data)."""
import numpy as np, pandas as pd
from utils.preprocessing import CROPS, FEATURES

def rule(n, p, k, ph):
    low_n, low_p, low_k = n < 280, p < 10, k < 108
    if ph < 5.5 or ph > 8.5: return "Organic Compost"
    if low_n and low_p and low_k: return "NPK 19-19-19"
    if low_p and low_k: return "NPK 10-26-26"
    if low_p: return "DAP"
    if low_k: return "MOP"
    if low_n: return "Urea"
    return "Organic Compost"

r = np.random.default_rng(42)
rows = []
for _ in range(4000):
    v = [r.uniform(80, 700), r.uniform(2, 45), r.uniform(40, 420), r.uniform(4.8, 9),
         r.uniform(15, 42), r.uniform(30, 95), r.uniform(10, 80)]
    rows.append([*np.round(v, 1), r.choice(CROPS), rule(*v[:4])])
pd.DataFrame(rows, columns=FEATURES + ["Fertilizer"]).to_csv("dataset/fertilizer.csv", index=False)
