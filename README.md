# Tiered Utility Billing Automation & Audit Engine

An automated Python tool designed to calculate utility electricity bills featuring complex multi-tier threshold constraints, dynamic seasonal rates, and regulatory surcharges. It includes a built-in discrepancy reconciliation engine to audit calculations against physical provider invoices.

## Key Features
* **Tiered Threshold Splitting:** Handles sequential allocation of consumption (kWh) across boundary-capped pricing tiers.
* **Dynamic Surcharges:** Adjusts outputs natively based on environmental taxes and peak-season multipliers.
* **Data Validation & Auditing:** Automated variance checker that detects discrepancies between internal telemetry and external payment statements using strict absolute tolerance thresholds.

## How It Works
The calculation steps follow a structured pipeline:
1. Input verification (rejects negative values or invalid types).
2. Boundary calculation loop for tier buckets.
3. Modification via scalar functions (Peak Multiplier, Clean Energy Tax).
4. Reconciles data with actual statement inputs to generate a telemetry health state (`MATCH` / `DISCREPANCY_DETECTED`).

## Getting Started
```bash
# Clone the repository
git clone [https://github.com/YOUR_USERNAME/tiered-billing-automation.git](https://github.com/YOUR_USERNAME/tiered-billing-automation.git)
cd tiered-billing-automation

# Execute the engine demo
python billing_engine.py