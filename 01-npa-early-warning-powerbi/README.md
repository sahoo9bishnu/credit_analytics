# NPA Early-Warning Dashboard (Power BI)

## Dashboard Preview
![NPA Early-Warning Dashboard Preview](./images/npa_ews_dashboard.png)

## Overview
A Power BI Early-Warning System (EWS) dashboard built from core banking extracts to monitor stressed accounts in real time and support weekly portfolio reviews, helping maintain Gross NPA below 2%.

## Key Metrics Tracked
- **SMA-0 / SMA-1 / SMA-2 Classification**: Tracks Days Past Due (DPD) buckets (1–30, 31–60, 61–90 days) before accounts slip into NPA (>90 DPD).
- **Overdue Interest & Minimum CADU Amount**: Highlights the exact Cash Recovery / Credit to Account Due (CADU) needed to regularize or prevent slippage.
- **Compliance Red Flags**: Flags pending limit renewals and overdue stock statements (>30/60/90 days) for Cash Credit and Working Capital facilities.

## Dataset Summary (`data/core_banking_ews_data.csv`)
- **Accounts**: 250 synthetic core banking loan accounts
- **Total Portfolio**: ~₹105.31 Crore
- **Gross NPA %**: 1.29% (below 2% threshold)

## How to Recreate in Power BI Desktop
1. Open Power BI Desktop and click **Get Data -> Text/CSV**, then load `data/core_banking_ews_data.csv`.
2. Copy the measures from `dax_measures.dax` into a dedicated `_Measures` table.
3. Build the 3-page layout:
   - **Page 1 (Executive EWS Summary)**: KPI cards (Total Outstanding, GNPA %, SMA Exposure, Min CADU), Donut chart by SMA Category, Bar chart of Top 10 Stressed Accounts.
   - **Page 2 (Slippage & Recovery Tracker)**: Matrix table filtered to SMA-1 & SMA-2 showing Overdue Interest and Min CADU Amount.
   - **Page 3 (Compliance & Covenant Monitoring)**: Pending Renewals and Stock Statement aging buckets by Branch & Segment.
