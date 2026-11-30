import os
import pandas as pd
import numpy as np

def run_mis_automation(input_path, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. Load & Clean Data
    df = pd.read_csv(input_path)
    initial_rows = len(df)
    
    # Remove duplicates
    df = df.drop_duplicates(subset=["Account_No"], keep="first").copy()
    
    # Standardize text fields
    df["Sector"] = df["Sector"].astype(str).str.strip().str.title()
    
    # Impute missing interest rates with sector median
    df["Interest_Rate_Pct"] = df.groupby("Sector")["Interest_Rate_Pct"].transform(
        lambda x: x.fillna(x.median())
    )
    
    # Derived metrics
    df["Utilization_Pct"] = np.round((df["Outstanding_Balance_Lakhs"] / df["Sanctioned_Amount_Lakhs"]) * 100, 2)
    df["Weighted_Yield_Numerator"] = df["Outstanding_Balance_Lakhs"] * df["Interest_Rate_Pct"]
    
    # 2. Portfolio-Level KPIs
    total_sanctioned_cr = df["Sanctioned_Amount_Lakhs"].sum() / 100
    total_disbursed_cr = df["Disbursed_Amount_Lakhs"].sum() / 100
    total_outstanding_cr = df["Outstanding_Balance_Lakhs"].sum() / 100
    portfolio_yield = df["Weighted_Yield_Numerator"].sum() / df["Outstanding_Balance_Lakhs"].sum()
    
    summary_df = pd.DataFrame({
        "Metric": [
            "Total Active Accounts",
            "Total Sanctioned (Rs. Cr)",
            "Total Disbursed (Rs. Cr)",
            "Total Outstanding (Rs. Cr)",
            "Weighted Average Yield (%)",
            "Duplicate Records Removed"
        ],
        "Value": [
            len(df),
            round(total_sanctioned_cr, 2),
            round(total_disbursed_cr, 2),
            round(total_outstanding_cr, 2),
            round(portfolio_yield, 2),
            initial_rows - len(df)
        ]
    })
    
    # 3. Sector-Wise Concentration & Yield
    sector_mis = df.groupby("Sector").agg(
        Accounts=("Account_No", "count"),
        Sanctioned_Cr=("Sanctioned_Amount_Lakhs", lambda x: round(x.sum() / 100, 2)),
        Disbursed_Cr=("Disbursed_Amount_Lakhs", lambda x: round(x.sum() / 100, 2)),
        Outstanding_Cr=("Outstanding_Balance_Lakhs", lambda x: round(x.sum() / 100, 2)),
        Weighted_Yield_Pct=("Weighted_Yield_Numerator", lambda x: round(x.sum() / df.loc[x.index, "Outstanding_Balance_Lakhs"].sum(), 2))
    ).reset_index()
    
    sector_mis["Concentration_Pct"] = np.round((sector_mis["Outstanding_Cr"] / total_outstanding_cr) * 100, 2)
    sector_mis = sector_mis.sort_values(by="Outstanding_Cr", ascending=False)
    
    # 4. Top 10 Borrower Concentration
    top10 = df.nlargest(10, "Outstanding_Balance_Lakhs")[
        ["Account_No", "Sector", "Risk_Rating", "Sanctioned_Amount_Lakhs", "Outstanding_Balance_Lakhs", "Interest_Rate_Pct"]
    ]
    
    # 5. Export Automated Excel MIS Report
    excel_path = os.path.join(output_dir, "Monthly_Loan_Portfolio_MIS.xlsx")
    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        summary_df.to_excel(writer, sheet_name="Executive_Summary", index=False)
        sector_mis.to_excel(writer, sheet_name="Sector_Concentration", index=False)
        top10.to_excel(writer, sheet_name="Top_10_Exposures", index=False)
        df.drop(columns=["Weighted_Yield_Numerator"]).to_excel(writer, sheet_name="Cleaned_Data", index=False)
        
    print(f"MIS Automation Complete! Report saved to: {excel_path}")
    print(summary_df.to_string(index=False))

if __name__ == "__main__":
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    run_mis_automation(
        input_path=os.path.join(base, "data", "raw_loan_portfolio.csv"),
        output_dir=os.path.join(base, "output")
    )
