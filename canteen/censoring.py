"""On sold-out days sales are only a lower bound on demand, so scale them up."""
UPLIFT = 1.3  # chosen on Nov 2025 to Jan 2026, see canteen/validate.py


def correct_sellouts(df, uplift=UPLIFT):
    out = df.copy()
    out["sold_qty"] = out.sold_qty * (1 + (uplift - 1) * out.sold_out)
    return out
