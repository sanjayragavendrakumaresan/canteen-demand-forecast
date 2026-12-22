"""Menu and simulation settings. Prices and costs are guesses: edit to match your canteen."""
# item: (category, price, unit cost, base daily demand)
MENU = {
    "aloo_samosa": ("snack", 12, 7, 120),
    "medu_vada": ("breakfast", 10, 5, 90),
    "idli": ("breakfast", 8, 4, 160),
    "dosa": ("breakfast", 35, 18, 110),
    "idiyappam": ("breakfast", 30, 16, 45),
    "biryani": ("lunch", 90, 55, 100),
    "bajji_bonda": ("snack", 10, 5, 130),
    "puffs": ("snack", 18, 11, 85),
    "tea_coffee": ("drink", 12, 5, 300),
    "rice_meals": ("lunch", 50, 30, 140),
}
START, END, SEED = "2025-06-01", "2026-05-31", 42
