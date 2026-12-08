Financial Transactions Cleaning and Visualization
A Python project that uses Pandas to clean financial transaction records and Matplotlib to visualize transaction statuses, monthly sales, and the top products by sales amount.
Data cleaning
1. Converted dates, prices, and quantities to the appropriate data types. Invalid dates and missing values were flagged for review.
2. Standardized payment method labels and merged Complete into Completed.
3. Removed extra copies of identical source rows when a transaction ID was present. Rows with missing IDs were kept for review.
4. Split the deduplicated data into records that passed the configured checks and records that still need review. The review checks cover missing IDs, dates, prices, quantities, or statuses, as well as negative prices and quantities.
Cleaning results
Measure	Rows
Original dataset	100,000
Exact duplicate copies removed	942
Rows after deduplication	99,058
Passed the configured checks (sales_ready.csv)	5,223
Flagged for review (sales_review.csv)	93,835


Visualizations
 
Chart	What it shows
Transaction statuses	Row counts for each status in sales_ready.csv
Monthly sales	Sales amount by transaction month for Completed rows
Top 10 products	Products ranked by sales amount for Completed rows


The sales calculation assumes that Price is a unit price and uses Quantity × Price. The charts use the 5,223 rows that passed the checks, about 5.3% of the deduplicated dataset. Sales figures describe only the completed transactions in that subset.
Project files
Path	Purpose
data/raw/dirty_financial_transactions.csv	Original transaction data
data/clean/sales_ready.csv	Dataset used for the charts
cleaning.py	Cleans, deduplicates, and splits the data
charts.py	Builds and saves the Matplotlib charts
sales_charts.png	Exported chart preview


Run locally
Open a terminal in the repository root and install the dependencies.
python -m pip install pandas matplotlib
The Python scripts use files in the working directory. For the folder layout above, copy the source CSV to the repository root before running the scripts.
Copy-Item data/raw/dirty_financial_transactions.csv .
python cleaning.py
python charts.py
The cleaning script writes sales_cleaned.csv, sales_deduplicated.csv, sales_ready.csv, and sales_review.csv. The visualization script reads the generated sales_ready.csv and saves sales_charts.png.
