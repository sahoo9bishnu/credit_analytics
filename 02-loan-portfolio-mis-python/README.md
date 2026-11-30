# Loan Portfolio Analytics & MIS Automation (Python)

## Dashboard Preview
![Loan Portfolio Analytics & MIS Preview](./images/loan_mis_summary.png)

## Overview
Automated Python (`pandas`) pipeline designed to clean raw account-level loan extracts across a ₹110 Crore portfolio and generate ready-to-share monthly MIS Excel reports. Reduces manual Excel effort by ~60% (saving ~20 hours/month).

## Key Features
- **Automated Data Cleaning**: Deduplicates account records, normalizes inconsistent sector labels, and imputes missing interest rates using sector medians.
- **Portfolio KPIs**: Computes total sanctions, disbursements, outstanding balances, utilization %, and weighted average portfolio yield.
- **Concentration Analysis**: Generates sector-wise exposure percentages and flags Top 10 borrower exposures.
- **Multi-Tab Excel Export**: Outputs `output/Monthly_Loan_Portfolio_MIS.xlsx` with separate tabs for Executive Summary, Sector Concentration, Top 10 Exposures, and Cleaned Data.

## How to Run
```bash
pip install pandas openpyxl numpy
python scripts/automate_mis.py
```
