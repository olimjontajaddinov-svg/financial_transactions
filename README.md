# 💳 Financial Transactions Data Cleaning & EDA

A Python data-cleaning and exploratory data analysis (EDA) workflow using **pandas** and **matplotlib** to standardize messy financial transaction records, validate calculated fields, and visualize key trends.

## 📌 Overview

Raw financial transaction datasets often contain inconsistent text formatting, missing or mixed-format dates, unparsed numbers, and mismatched totals. This project cleans the dataset step by step and generates visualizations covering:

* 📊 Missingness rates across columns
* 💳 Payment method distribution
* 📌 Transaction status breakdown
* 📈 Transaction volume and spending trends over time

## 🛠️ Tech Stack

* **Language:** Python 3
* **Data Manipulation:** `pandas`
* **Data Visualization:** `matplotlib`
* **Environment:** VS Code / Jupyter / Terminal

## 📁 Project Structure

```text
.
├── data/
│   ├── dirty_financial_transactions.csv    # Original raw dataset
│   └── cleaned_financial_transactions.csv  # Cleaned output dataset
├── scripts/
│   └── clean_transactions.py               # Data cleaning & visualization script
├── outputs/                                # Saved charts / figures
└── README.md
