# Financial Transactions Cleaning and Visualization

A Python project that uses **Pandas** to clean financial transaction data and **Matplotlib** to visualize transaction statuses, monthly sales, and top products.

## Data Cleaning

- Converted transaction dates, prices, and quantities to the appropriate data types.
- Standardized payment method labels and merged `Complete` into `Completed`.
- Removed exact duplicate copies when a transaction ID was present.
- Flagged missing values, invalid dates, negative prices, and negative quantities for review.

## Cleaning Results

| Measure | Rows |
| --- | ---: |
| Original dataset | 100,000 |
| Exact duplicate copies removed | 942 |
| Rows after deduplication | 99,058 |
| Rows that passed the quality checks | 5,223 |
| Rows flagged for review | 93,835 |

## Dashboard Preview

![Matplotlib dashboard showing transaction statuses, monthly sales, and the top 10 products](./images/sales_charts.png)

| Chart | What it shows |
| --- | --- |
| Transaction Statuses | Record count by status in the analysis-ready dataset |
| Monthly Sales | Sales amount by month for completed transactions |
| Top 10 Products | Products ranked by sales amount from completed transactions |

Sales amount is calculated as `Quantity × Price`, assuming `Price` is the unit price. The dashboard uses the 5,223 records that passed the quality checks, so it describes that subset of the dataset.

## Project Files

| File | Purpose |
| --- | --- |
| `data/raw/dirty_financial_transactions.csv` | Original transaction data |
| `data/clean/sales_ready.csv` | Dataset used for the dashboard |
| `cleaning.py` | Cleans, deduplicates, and splits the data |
| `charts.py` | Creates and exports the Matplotlib dashboard |
| `sales_charts.png` | Dashboard preview |

## Run Locally

From the repository root, install the dependencies:

```powershell
python -m pip install pandas matplotlib
```

The scripts read and write files in the working directory. Copy the raw CSV to the repository root, then run:

```powershell
Copy-Item data/raw/dirty_financial_transactions.csv .
python cleaning.py
python charts.py
```

The cleaning script generates `sales_cleaned.csv`, `sales_deduplicated.csv`, `sales_ready.csv`, and `sales_review.csv`. The visualization script reads `sales_ready.csv` and saves `sales_charts.png`.
