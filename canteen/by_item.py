"""Profit per item, model against canteen habit. Run: python -m canteen.by_item"""
import pandas as pd
from .decision import recommend
from .evaluate import score, split
from .features import add_features
from .generate import generate
from .run import ROOT

if __name__ == "__main__":
    train, test = split(add_features(generate()))
    test = test.assign(model_qty=recommend(train, test))
    lines = ["# Profit by item (seed 42, uplift 1.15)", "", "| item | habit ₹ | model ₹ | difference ₹ |", "|---|---|---|---|"]
    for item, g in test.groupby("item"):
        h = score(g, g.prepared_qty)["profit_rs"]
        m = score(g, g.model_qty)["profit_rs"]
        lines.append(f"| {item} | {h} | {m} | {m - h} |")
    (ROOT / "docs" / "by_item.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
