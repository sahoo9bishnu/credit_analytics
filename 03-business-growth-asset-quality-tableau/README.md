# Business Growth & Asset-Quality Reporting (Tableau)

## Dashboard Preview
![Business Growth & Asset-Quality Dashboard Preview](./images/growth_asset_quality_dashboard.png)

## Overview
Tableau executive reporting suite designed for branch and regional portfolio reviews, providing a unified view of **~51% portfolio growth**, target achievement, segment-wise exposure, cross-sell performance, and asset-quality trends.

## Dataset (`data/business_growth_asset_quality.csv`)
- **Timeframe**: 18-month monthly time series (Apr 2025 – Sep 2026)
- **Dimensions**: Branch, Segment (MSME, Retail, Agriculture, Corporate)
- **Metrics**: Actual vs. Target Portfolio (₹ Cr), NPA Amount (₹ Cr), Cross-Sell Units vs. Target

## Recommended Tableau Calculated Fields
```text
// Target Achievement %
SUM([Actual_Portfolio_Cr]) / SUM([Target_Portfolio_Cr])

// GNPA %
SUM([NPA_Amount_Cr]) / SUM([Actual_Portfolio_Cr])

// Cross-Sell Achievement %
SUM([Cross_Sell_Units]) / SUM([Cross_Sell_Target])
```

## Dashboard Architecture
1. **Growth vs. Target Trend**: Dual-axis line & bar chart tracking monthly portfolio expansion against targets.
2. **Segment & Branch Exposure**: Treemap / stacked bar showing portfolio mix and regional contribution.
3. **Asset Quality & Cross-Sell**: Combo chart overlaying GNPA % trend against cross-sell achievement.
