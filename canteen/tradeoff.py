"""Waste against missed sales for different waste penalties. Run: python -m canteen.tradeoff"""
from .decision import recommend
from .evaluate import score, split
from .features import add_features
from .generate import generate
from .run import ROOT, to_markdown
import pandas as pd

if __name__ == "__main__":
    runs = []
    for seed in range(40, 45):
        train, test = split(add_features(generate(seed)))
        rows = {"canteen habit": score(test, test.prepared_qty)}
        for p in (0.0, 0.25, 0.5, 1.0):
            rows[f"model, waste penalty {p}"] = score(test, recommend(train, test, waste_penalty=p))
        runs.append(pd.DataFrame(rows).T)
    text = "# Waste against missed sales (synthetic, 5 seeds, Feb to May 2026)\n\n" + to_markdown(sum(runs) / len(runs))
    (ROOT / "docs" / "tradeoff.md").write_text(text)
    print(text)
