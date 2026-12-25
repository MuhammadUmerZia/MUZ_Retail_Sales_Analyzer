# MUZ Retail Sales Analyzer

A Python tool that reads sales CSV files, validates each transaction, removes duplicate transaction IDs, and produces a sales summary. Rows that fail validation or are duplicates are saved to separate files for review.
"The included CSV is generated sample data for demonstration."

## Business Problem

Sales records often contain missing customer or product names, invalid amounts, malformed rows, and repeated transactions. These problems affect the accuracy of sales reports.

This tool finds those problems, keeps the valid unique transactions, and saves every rejected row with its reason so it can be reviewed and corrected.

## Features

- Reads CSV sales files and checks the header.
- Validates customer names, product names and transaction amounts.
- Detects malformed rows (wrong number of columns).
- Detects duplicate transaction IDs and keeps the first valid copy only.
- Writes two output files:
  - a **clean file** with valid, unique transactions
  - a **rejected file** with every removed row
- Tracks the reason for each rejection.
- Calculates:
  - Total sales
  - Number of valid transactions
  - Average transaction value
  - Highest and lowest transaction value
- Handles a missing input file with a clear message.
- Uses `pathlib` for file paths.

## Technologies Used

- **Python 3**: core language
- **csv module**: reading and writing CSV files
- **pathlib**: file and folder paths
- **Exception handling**: missing files
- **Functions**: reusable validation and calculation logic

## Project Structure

```text
MUZ_Retail_Sales_Analyzer/
│
├── main.py
├── data/
│   └── muz_retail_sales.csv
├── output/
│   ├── muz_retail_sales_clean.csv      (created by the program)
│   └── muz_retail_sales_rejected.csv   (created by the program)
└── README.md
```

## Installation and Usage

### Requirements

- Python 3.x

### Setup

1. Download or clone this project.
2. Place your sales CSV file in the `data/` folder, named `muz_retail_sales.csv`.
3. To use a different filename, change the path in `main.py`.

### Run the Program

Open a terminal in the project folder and run:

```bash
python main.py
```

### Output

The program prints the sales summary in the terminal and creates two files in the `output/` folder:

- `muz_retail_sales_clean.csv`: valid, unique transactions only
- `muz_retail_sales_rejected.csv`: rejected rows, each with its original data, for review and correction

## Sample Results

Tested on a sample retail sales dataset of 1,000 rows.

| Metric | Result |
|---|---:|
| Valid Transactions | 954 |
| Rejected Transactions | 46 |
| Total Sales | $384,540.85 |
| Average Transaction Value | 403.08 |
| Highest Transaction Value | 4200.00 |
| Lowest Transaction Value | 5.00 |

### Rejection Breakdown

| Reason | Count |
|---|---:|
| Duplicate Transaction ID | 19 |
| Missing Customer Name | 17 |
| Missing Product Name | 10 |
| Invalid Amount | 1 |
| Malformed Row | 0 |

A row can fail more than one check, so the reason counts can add up to more than the number of rejected rows.

## What It Does Not Do Yet

- Output is CSV only. No Excel or PDF reports yet.
- Duplicates are detected by transaction ID only, not by matching other fields.
- There is no database, dashboard or web interface.
- Currency, date format and product-name inconsistencies are not checked.

## Project Purpose

This project shows practical Python skills for business data: validation, error reporting, duplicate removal and clean output. It is part of my portfolio in Python automation for small businesses.

---

**Author:** Muhammad Umer Zia
**Project:** MUZ Retail Sales Analyzer
**Version:** 1.0
