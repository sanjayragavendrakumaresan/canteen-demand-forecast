"""Compare methods on February to May 2026. Run: python -m canteen.run"""
from pathlib import Path
import pandas as pd
from . import baselines
from .decision import recommend
from .evaluate import score, split
from .features import add_features
from .generate import generate

ROOT = Path(__file__).resolve().parents[1]


def compare(seed=42):
    data = add_features(generate(seed))
    train, test = split(data)
    results = {
        "canteen habit": score(test, baselines.canteen_habit(test)),
        "same as last week": score(test, baselines.same_as_last_week(test)),
        "recent average": score(test, baselines.recent_average(test)),
    }
    for up in (1.0, 1.15, 1.3):
        results[f"model, sell-out uplift {up}"] = score(test, recommend(train, test, up))
    return pd.DataFrame(results).T


def to_markdown(t):
    head = "| method | " + " | ".join(t.columns) + " |\n|" + "---|" * (len(t.columns) + 1)
    body = "\n".join(f"| {i} | " + " | ".join(f"{v:.1f}" if c == "mae" else f"{v:.0f}" for c, v in r.items()) + " |"
                     for i, r in t.iterrows())
    return head + "\n" + body + "\n"


NOTES = """
## Reading this honestly
- The uplift of 1.3 was chosen on November to January. At 1.3 the model earns about 8% more
  than the canteen's habit, misses about half as many sales and wastes over twice as much.
- February to May is not a fully untouched test: it had been looked at before this change.
- Scoring uses true demand, which a real canteen never sees.
- Profit ignores the cost of unhappy students and any resale of leftovers.
"""


if __name__ == "__main__":
    tables = [compare(s) for s in range(40, 45)]
    mean = sum(tables) / len(tables)
    text = "# Results (synthetic data, average of 5 seeds)\n\nTest period: 1 February to 31 May 2026.\n\n" + to_markdown(mean) + NOTES
    (ROOT / "docs" / "results.md").write_text(text)
    print(text)
