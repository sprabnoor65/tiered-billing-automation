import json
import math
from typing import Dict, Any, Tuple

# Define our complex tiered thresholds and dynamic rates
# Tier format: (upper_limit, rate_per_kwh) -> None means no upper limit
TIER_SCHEDULE = [
    (100, 0.12),  # Tier 1: 0 - 100 kWh
    (300, 0.18),  # Tier 2: 101 - 300 kWh
    (None, 0.24)  # Tier 3: 301+ kWh
]

DYNAMIC_FACTORS = {
    "clean_energy_surcharge": 0.05,  # 5% flat tax on usage charge
    "fixed_service_fee": 15.00,       # Monthly fixed connection fee
    "peak_season_multiplier": 1.15    # 15% increase applied to rates in summer
}

def calculate_electricity_bill(kwh_usage: float, is_peak_season: bool = False) -> Tuple[float, Dict[str, float]]:
    """
    Calculates the breakdown of an electricity bill using tiered thresholds and dynamic rates.
    """
    # 1. Input Data Validation
    if not isinstance(kwh_usage, (int, float)) or kwh_usage < 0:
        raise ValueError("Invalid Input: Consumption must be a non-negative number.")

    remaining_kwh = kwh_usage
    base_usage_charge = 0.0
    previous_limit = 0
    tier_breakdown = {}

    # 2. Tiered Calculation Logic Flow
    for i, (limit, rate) in enumerate(TIER_SCHEDULE):
        current_rate = rate * DYNAMIC_FACTORS["peak_season_multiplier"] if is_peak_season else rate
        
        if limit is None:
            # Final tier (catch-all for remaining usage)
            tier_charge = remaining_kwh * current_rate
            base_usage_charge += tier_charge
            tier_breakdown[f"Tier_{i+1}"] = round(tier_charge, 2)
            break
        else:
            # Determine how many kWh fall into the current tier
            tier_capacity = limit - previous_limit
            kwh_in_tier = min(remaining_kwh, tier_capacity)
            
            if kwh_in_tier > 0:
                tier_charge = kwh_in_tier * current_rate
                base_usage_charge += tier_charge
                tier_breakdown[f"Tier_{i+1}"] = round(tier_charge, 2)
                remaining_kwh -= kwh_in_tier
                
            previous_limit = limit

    # 3. Apply Dynamic Surcharges and Fees
    surcharge = base_usage_charge * DYNAMIC_FACTORS["clean_energy_surcharge"]
    total_bill = base_usage_charge + surcharge + DYNAMIC_FACTORS["fixed_service_fee"]

    detailed_breakdown = {
        "base_usage_charge": round(base_usage_charge, 2),
        "clean_energy_surcharge": round(surcharge, 2),
        "fixed_service_fee": DYNAMIC_FACTORS["fixed_service_fee"],
        "total_calculated_bill": round(total_bill, 2),
        **tier_breakdown
    }

    return detailed_breakdown["total_calculated_bill"], detailed_breakdown


def audit_billing_discrepancy(calculated_amount: float, actual_statement_amount: float, tolerance: float = 0.02) -> Dict[str, Any]:
    """
    Compares calculated output against actual energy consumption statements to flag discrepancies.
    """
    variance = actual_statement_amount - calculated_amount
    
    # Use math.isclose to handle floating-point arithmetic precision gracefully
    if math.isclose(calculated_amount, actual_statement_amount, abs_tol=tolerance):
        status = "MATCH"
        action_required = "None. Internal logs reconcile with payment processing statement."
    else:
        status = "DISCREPANCY_DETECTED"
        action_required = "Flag statement for manual billing audit. Check tier crossover boundaries or dynamic multiplier errors."

    return {
        "status": status,
        "calculated_amount": calculated_amount,
        "actual_amount": actual_statement_amount,
        "variance": round(variance, 2),
        "action_required": action_required
    }


# --- Demonstration Execution ---
if __name__ == "__main__":
    print("=== Processing Utility Billing Record ===")
    
    # Simulate a customer record with 350 kWh usage, summer peak season active
    simulated_usage = 350.0
    actual_provider_invoice = 88.50  # Let's say the provider charged this amount
    
    # Execute Calculation Engine
    total, breakdown = calculate_electricity_bill(simulated_usage, is_peak_season=True)
    
    print(f"\n[+] Input Consumption: {simulated_usage} kWh (Peak Season: True)")
    print(json.dumps(breakdown, indent=4))
    
    # Execute Validation / Audit Logic
    print("\n=== Running Discrepancy Reconciliation Audit ===")
    audit_results = audit_billing_discrepancy(total, actual_provider_invoice)
    print(json.dumps(audit_results, indent=4))