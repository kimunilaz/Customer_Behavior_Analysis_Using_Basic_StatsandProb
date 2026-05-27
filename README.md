# Customer_Behavior_Analysis_Using_Basic_StatsandProb
This project applies probability and statistics to analyze customer purchasing behavior in retail businesses. Using transaction data and Python-based analysis, it identifies buying patterns, estimates purchase probabilities, explores product relationships, and predicts customer spending. 
# Retail Purchasing Behaviour — Interactive Demo

A simple command-line demo that illustrates the five statistical analyses from the project
**"Using Probability and Statistics to Predict Customer Purchasing Behaviour"**.

---

## Requirements

- Python 3.x (no external libraries needed — uses built-in `math` only)

---

## How to Run

```bash
python retail_stats_demo.py
```

You will see a menu. Type a number and press Enter to explore each analysis.

---

## Menu Options

| Option | Analysis | What you enter |
|--------|----------|----------------|
| 1 | Descriptive Statistics | Nothing — results display automatically |
| 2 | Probability Analysis | A product name; optionally a second product for conditional probability |
| 3 | Correlation Analysis | Your own x/y data points to compute Pearson's r |
| 4 | Regression — Predict Spend | A basket size (number of items) |
| 5 | Market Basket Analysis | Optionally a product pair to look up its association rule |
| q | Quit | — |

---

## Dataset (built-in)

The dataset is embedded directly in the script — no file to download.

- **600** simulated grocery transactions
- **10 products:** Milk, Bread, Eggs, Butter, Cheese, Coffee, Cereal, Yogurt, Tea, Juice
- **Regression model:** ŷ = 8.45 + 6.32 × basket\_size (R² = 0.61)

---

## Example Session

```
Select an analysis: 2

  Products: Milk, Bread, Eggs, Butter, Cheese, Coffee, Cereal, Yogurt, Tea, Juice
  Enter a product to find its purchase probability: Bread

  P(Bread) = 252/600 = 0.4200  (42.0%)

  Given that a customer bought X, what is P(this product | X)? [y/n]: y
  Enter the 'given' product (X): Milk

  P(Bread | Milk) = 0.2200 / 0.3800 = 0.5789  (57.9%)
```

---

## File Structure

```
retail_stats_demo.py   ← the only file you need
README.md
```

---

## Project Context

This demo accompanies the undergraduate research project submitted to the
Department of Mathematics and Statistics, May 2026.
