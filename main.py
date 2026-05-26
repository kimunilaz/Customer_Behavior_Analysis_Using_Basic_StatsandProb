"""
Retail Purchasing Behaviour — Simple Demo
Based on: "Using Probability and Statistics to Predict Customer Purchasing Behaviour"
Dataset: 600 simulated grocery transactions
"""

import math

# ── Dataset (from the report) ──────────────────────────────────────────────────

TOTAL_TRANSACTIONS = 600

# Product purchase frequencies
PRODUCTS = {
    "Milk":   228,
    "Bread":  252,
    "Eggs":   204,
    "Butter": 186,
    "Cheese": 162,
    "Coffee": 150,
    "Cereal": 144,
    "Yogurt": 138,
    "Tea":    126,
    "Juice":  108,
}

# Joint frequencies for conditional probability (both products bought together)
JOINT = {
    ("Bread",  "Milk"):   132,
    ("Bread",  "Butter"): 168,   # support 0.28 × 600
    ("Eggs",   "Cheese"): 114,   # support 0.19 × 600
    ("Coffee", "Milk"):   102,   # support 0.17 × 600
    ("Cereal", "Milk"):    96,   # support 0.16 × 600
    ("Milk",   "Bread"):  132,
    ("Butter", "Bread"):  168,
    ("Cheese", "Eggs"):   114,
    ("Milk",   "Coffee"): 102,
    ("Milk",   "Cereal"):  96,
}

# Regression model: ŷ = 8.45 + 6.32 × basket_size
INTERCEPT = 8.45
SLOPE     = 6.32

# Descriptive stats (from the report)
DESC_STATS = {
    "Mean transaction":    "£42.30",
    "Median transaction":  "£38.50",
    "Modal transaction":   "£29.99",
    "Min transaction":     "£4.75",
    "Max transaction":     "£147.60",
    "Std deviation (σ)":   "£21.45",
    "Mean basket size":    "5.6 items",
}

# Association rules
RULES = [
    ("Bread",  "Butter", 0.28, 0.67, 2.14),
    ("Milk",   "Bread",  0.22, 0.58, 1.38),
    ("Eggs",   "Cheese", 0.19, 0.61, 1.87),
    ("Coffee", "Milk",   0.17, 0.68, 1.79),
    ("Cereal", "Milk",   0.16, 0.67, 1.76),
]

# ── Helper ─────────────────────────────────────────────────────────────────────

def divider(title=""):
    if title:
        print(f"\n{'─'*10} {title} {'─'*10}")
    else:
        print("─" * 40)

def pick_product(prompt):
    keys = list(PRODUCTS.keys())
    print(f"\n  Products: {', '.join(keys)}")
    while True:
        name = input(f"  {prompt}: ").strip().title()
        if name in PRODUCTS:
            return name
        print(f"  ✗ '{name}' not found. Try again.")

# ── Modules ────────────────────────────────────────────────────────────────────

def show_descriptive_stats():
    divider("1. Descriptive Statistics")
    print("  Summary of 600 transaction records:\n")
    for stat, val in DESC_STATS.items():
        print(f"    {stat:<25} {val}")
    print("\n  Interpretation:")
    print("  • Mean > Median → right-skewed distribution (a few large baskets")
    print("    pull the average up).")
    print("  • σ = £21.45 shows wide variability — no single 'typical' customer.")


def show_probability():
    divider("2. Probability Analysis")
    product = pick_product("Enter a product to find its purchase probability")

    freq = PRODUCTS[product]
    prob = freq / TOTAL_TRANSACTIONS
    print(f"\n  P({product}) = {freq}/{TOTAL_TRANSACTIONS} = {prob:.4f}  ({prob*100:.1f}%)")

    # Offer conditional probability
    print("\n  Would you like a conditional probability too?")
    choice = input("  Given that a customer bought X, what is P(this product | X)? [y/n]: ").strip().lower()
    if choice == "y":
        given = pick_product("Enter the 'given' product (X)")
        key   = (given, product)
        if key in JOINT:
            joint_freq = JOINT[key]
            joint_prob = joint_freq / TOTAL_TRANSACTIONS
            cond_prob  = joint_prob / (PRODUCTS[given] / TOTAL_TRANSACTIONS)
            print(f"\n  P({product} | {given}) = P({product} ∩ {given}) / P({given})")
            print(f"                       = {joint_prob:.4f} / {PRODUCTS[given]/TOTAL_TRANSACTIONS:.4f}")
            print(f"                       = {cond_prob:.4f}  ({cond_prob*100:.1f}%)")
            print(f"\n  Unconditional P({product}) was {prob*100:.1f}%.")
            if cond_prob > prob:
                print(f"  → Knowing the customer bought {given} raises the chance of {product}")
                print(f"    by {(cond_prob - prob)*100:.1f} percentage points.")
        else:
            print(f"\n  (No joint data available for {given} → {product} in this dataset.)")


def show_correlation():
    divider("3. Correlation Analysis")
    print("  From the report (Pearson's r):\n")
    print("    Basket size  vs  Transaction value  :  r = 0.78  (strong positive)")
    print("    Visit freq.  vs  Avg transaction    :  r = 0.31  (weak positive)")
    print("\n  Enter two numbers below to see how correlation is calculated:\n")

    raw_x = input("  Enter 3–6 basket sizes (space-separated), e.g. 3 5 7 4 6: ").split()
    raw_y = input("  Enter matching spend values £ (space-separated),  e.g. 22 40 51 30 45: ").split()

    try:
        x = [float(v) for v in raw_x]
        y = [float(v) for v in raw_y]
        if len(x) != len(y) or len(x) < 2:
            print("  ✗ Need equal-length lists with at least 2 values.")
            return

        n    = len(x)
        xbar = sum(x) / n
        ybar = sum(y) / n
        num  = sum((xi - xbar) * (yi - ybar) for xi, yi in zip(x, y))
        den  = math.sqrt(sum((xi - xbar)**2 for xi in x) *
                         sum((yi - ybar)**2 for yi in y))
        r    = num / den
        print(f"\n  Your r = {r:.4f}")
        strength = ("strong" if abs(r) >= 0.7 else
                    "moderate" if abs(r) >= 0.4 else "weak")
        direction = "positive" if r > 0 else "negative"
        print(f"  → {strength.capitalize()} {direction} correlation.")
    except ValueError:
        print("  ✗ Please enter numbers only.")


def show_regression():
    divider("4. Regression — Predict Spending")
    print(f"  Model from report:  ŷ = {INTERCEPT} + {SLOPE} × basket_size")
    print(f"  R² = 0.61  (61% of spending variance explained by basket size)\n")

    while True:
        raw = input("  Enter basket size (number of items, e.g. 5): ").strip()
        try:
            basket = float(raw)
            if basket < 0:
                print("  ✗ Basket size must be non-negative.")
                continue
            break
        except ValueError:
            print("  ✗ Please enter a number.")

    predicted = INTERCEPT + SLOPE * basket
    print(f"\n  Predicted spend = {INTERCEPT} + {SLOPE} × {basket:.0f}")
    print(f"                  = £{predicted:.2f}")
    print(f"\n  Each additional item adds ~£{SLOPE:.2f} to the total.")


def show_market_basket():
    divider("5. Market Basket Analysis (Apriori)")
    print("  Top association rules (min support = 0.15):\n")
    print(f"  {'Rule':<22} {'Support':>8} {'Confidence':>12} {'Lift':>7}")
    print("  " + "-" * 55)
    for antec, conseq, sup, conf, lift in RULES:
        rule_str = f"{antec} → {conseq}"
        print(f"  {rule_str:<22} {sup:>8.2f} {conf:>12.2f} {lift:>7.2f}")

    print("\n  Want to look up a specific rule?")
    choice = input("  [y/n]: ").strip().lower()
    if choice == "y":
        a = pick_product("Enter the antecedent product (A in A → B)")
        b = pick_product("Enter the consequent product  (B in A → B)")
        match = [r for r in RULES if r[0] == a and r[1] == b]
        if match:
            _, _, sup, conf, lift = match[0]
            print(f"\n  Rule: {a} → {b}")
            print(f"    Support    = {sup:.2f}  ({sup*TOTAL_TRANSACTIONS:.0f} transactions)")
            print(f"    Confidence = {conf:.2f}  (P({b}|{a}) = {conf*100:.0f}%)")
            print(f"    Lift       = {lift:.2f}  ({'positive association' if lift > 1 else 'no association'})")
            if lift > 1:
                print(f"\n  → Co-occurrence is {lift:.2f}× more likely than if independent.")
                print(f"    Retail action: place {b} near {a}, or bundle-promote them.")
        else:
            print(f"\n  No rule found for {a} → {b} in the top-5 list.")

# ── Main menu ──────────────────────────────────────────────────────────────────

MENU = {
    "1": ("Descriptive Statistics",    show_descriptive_stats),
    "2": ("Probability Analysis",      show_probability),
    "3": ("Correlation Analysis",      show_correlation),
    "4": ("Regression — Predict Spend",show_regression),
    "5": ("Market Basket Analysis",    show_market_basket),
}

def main():
    print("\n" + "=" * 44)
    print("  Retail Purchasing Behaviour — Demo")
    print("  600 simulated grocery transactions")
    print("=" * 44)

    while True:
        print("\n  Select an analysis:")
        for key, (label, _) in MENU.items():
            print(f"    [{key}] {label}")
        print("    [q] Quit")

        choice = input("\n  Your choice: ").strip().lower()
        if choice == "q":
            print("\n  Goodbye!\n")
            break
        elif choice in MENU:
            MENU[choice][1]()
        else:
            print("  ✗ Invalid choice.")

if __name__ == "__main__":
    main()