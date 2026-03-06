"""
Day 7 PM Take-Home Assignment — Part B (Stretch)
Extended Finance Calculator: Indian Formatting, Comparison Table & Health Score
IIT Gandhinagar · PG Diploma AI-ML
"""


def format_inr(amount: float) -> str:
    """
    Format a float as Indian Rupee using the Indian number system.

    Uses the Indian lakh/crore grouping convention:
    - Last 3 digits form the first group (hundreds)
    - Every subsequent group has 2 digits
    Example: 1200000 → ₹12,00,000.00
    """
    is_negative = amount < 0
    amount = abs(amount)
    integer_part = int(amount)
    decimal_part = round((amount - integer_part) * 100)

    s = str(integer_part)
    if len(s) <= 3:
        formatted = s
    else:
        formatted = s[-3:]
        s = s[:-3]
        while s:
            formatted = s[-2:] + "," + formatted
            s = s[:-2]

    sign = "-" if is_negative else ""
    return f"₹{sign}{formatted}.{decimal_part:02d}"


def get_float_input(prompt: str, min_val: float = None, max_val: float = None) -> float:
    """Prompt the user for a validated float input."""
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value < min_val:
                print(f"  ✗ Must be >= {min_val}. Try again.")
                continue
            if max_val is not None and value > max_val:
                print(f"  ✗ Must be <= {max_val}. Try again.")
                continue
            return value
        except ValueError:
            print("  ✗ Invalid number. Please try again.")


def get_string_input(prompt: str) -> str:
    """Prompt the user for a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ✗ Cannot be empty. Try again.")


def collect_employee_data(label: str) -> dict:
    """Collect and validate financial data for one employee."""
    print(f"\n--- Enter details for {label} ---")
    employee_name = get_string_input("  Name               : ")
    annual_salary = get_float_input("  Annual Salary (₹)  : ", min_val=0.01)
    tax_bracket_pct = get_float_input("  Tax Bracket (%)    : ", min_val=0.0, max_val=50.0)
    monthly_rent = get_float_input("  Monthly Rent (₹)   : ", min_val=0.01)
    savings_goal_pct = get_float_input("  Savings Goal (%)   : ", min_val=0.0, max_val=100.0)

    return {
        "employee_name": employee_name,
        "annual_salary": annual_salary,
        "tax_bracket_pct": tax_bracket_pct,
        "monthly_rent": monthly_rent,
        "savings_goal_pct": savings_goal_pct,
    }


def calculate_financials(data: dict) -> dict:
    """Compute all financial metrics for a given employee data dict."""
    annual_salary = data["annual_salary"]
    tax_bracket_pct = data["tax_bracket_pct"]
    monthly_rent = data["monthly_rent"]
    savings_goal_pct = data["savings_goal_pct"]

    monthly_gross = annual_salary / 12
    monthly_tax = monthly_gross * (tax_bracket_pct / 100)
    monthly_net = monthly_gross - monthly_tax
    rent_ratio = (monthly_rent / monthly_net) * 100 if monthly_net > 0 else 0.0
    monthly_savings = monthly_net * (savings_goal_pct / 100)
    disposable_income = monthly_net - monthly_rent - monthly_savings
    disposable_pct = (disposable_income / monthly_net) * 100 if monthly_net > 0 else 0.0

    return {
        "monthly_gross": monthly_gross,
        "monthly_tax": monthly_tax,
        "monthly_net": monthly_net,
        "rent_ratio": rent_ratio,
        "monthly_savings": monthly_savings,
        "disposable_income": disposable_income,
        "disposable_pct": disposable_pct,
        "annual_tax": monthly_tax * 12,
        "annual_savings": monthly_savings * 12,
        "annual_rent": monthly_rent * 12,
    }


def compute_health_score(data: dict, financials: dict) -> dict:
    """
    Compute a financial health score (0–100) based on three sub-scores:

    1. Rent Score (0–40 pts):  rent ratio < 30% → 40, 30–40% → 25, 40–50% → 10, >50% → 0
    2. Savings Score (0–35 pts): savings_goal_pct >= 20% → 35, 10–20% → 20, 5–10% → 10, <5% → 0
    3. Disposable Score (0–25 pts): disposable_pct >= 30% → 25, 20–30% → 15, 10–20% → 8, <10% → 0

    Returns a dict with sub-scores, total score, and a rating label.
    """
    rent_ratio = financials["rent_ratio"]
    savings_pct = data["savings_goal_pct"]
    disposable_pct = financials["disposable_pct"]

    # Sub-score 1: Rent ratio
    if rent_ratio < 30:
        rent_score = 40
    elif rent_ratio < 40:
        rent_score = 25
    elif rent_ratio < 50:
        rent_score = 10
    else:
        rent_score = 0

    # Sub-score 2: Savings rate
    if savings_pct >= 20:
        savings_score = 35
    elif savings_pct >= 10:
        savings_score = 20
    elif savings_pct >= 5:
        savings_score = 10
    else:
        savings_score = 0

    # Sub-score 3: Disposable income percentage
    if disposable_pct >= 30:
        disposable_score = 25
    elif disposable_pct >= 20:
        disposable_score = 15
    elif disposable_pct >= 10:
        disposable_score = 8
    else:
        disposable_score = 0

    total = rent_score + savings_score + disposable_score

    if total >= 80:
        rating = "Excellent 🟢"
    elif total >= 60:
        rating = "Good 🟡"
    elif total >= 40:
        rating = "Fair 🟠"
    else:
        rating = "Needs Attention 🔴"

    return {
        "rent_score": rent_score,
        "savings_score": savings_score,
        "disposable_score": disposable_score,
        "total": total,
        "rating": rating,
    }


def print_comparison_table(
    data1: dict, fin1: dict, hs1: dict,
    data2: dict, fin2: dict, hs2: dict,
) -> None:
    """Print a side-by-side comparison table for two employees."""
    n1 = data1["employee_name"][:16]
    n2 = data2["employee_name"][:16]

    sep = "═" * 56
    div = "─" * 56

    print(f"\n{sep}")
    print("        EMPLOYEE SIDE-BY-SIDE COMPARISON")
    print(sep)
    print(f"{'Metric':<22} {n1:>15} {n2:>15}")
    print(div)

    rows = [
        ("Annual Salary", format_inr(data1["annual_salary"]), format_inr(data2["annual_salary"])),
        ("Monthly Gross", format_inr(fin1["monthly_gross"]), format_inr(fin2["monthly_gross"])),
        ("Tax %", f"{data1['tax_bracket_pct']:.1f}%", f"{data2['tax_bracket_pct']:.1f}%"),
        ("Monthly Net", format_inr(fin1["monthly_net"]), format_inr(fin2["monthly_net"])),
        ("Monthly Rent", format_inr(data1["monthly_rent"]), format_inr(data2["monthly_rent"])),
        ("Rent Ratio", f"{fin1['rent_ratio']:.1f}%", f"{fin2['rent_ratio']:.1f}%"),
        ("Savings %", f"{data1['savings_goal_pct']:.1f}%", f"{data2['savings_goal_pct']:.1f}%"),
        ("Monthly Savings", format_inr(fin1["monthly_savings"]), format_inr(fin2["monthly_savings"])),
        ("Disposable", format_inr(fin1["disposable_income"]), format_inr(fin2["disposable_income"])),
        ("Disposable %", f"{fin1['disposable_pct']:.1f}%", f"{fin2['disposable_pct']:.1f}%"),
    ]

    for label, v1, v2 in rows:
        print(f"{label:<22} {v1:>15} {v2:>15}")

    print(div)
    print("Financial Health Score:")
    print(f"  {'Rent Score (max 40)':<20} {hs1['rent_score']:>15} {hs2['rent_score']:>15}")
    print(f"  {'Savings Score (max 35)':<20} {hs1['savings_score']:>15} {hs2['savings_score']:>15}")
    print(f"  {'Disposable (max 25)':<20} {hs1['disposable_score']:>15} {hs2['disposable_score']:>15}")
    print(div)
    print(f"  {'TOTAL SCORE (/ 100)':<20} {hs1['total']:>15} {hs2['total']:>15}")
    print(f"  {'Rating':<20} {hs1['rating']:>15} {hs2['rating']:>15}")
    print(sep)


def main():
    """Main entry point: collect data for 2 employees and compare them."""
    print("═" * 56)
    print("  Extended Finance Calculator — Comparison Mode")
    print("═" * 56)

    data1 = collect_employee_data("Employee 1")
    data2 = collect_employee_data("Employee 2")

    fin1 = calculate_financials(data1)
    fin2 = calculate_financials(data2)

    hs1 = compute_health_score(data1, fin1)
    hs2 = compute_health_score(data2, fin2)

    print_comparison_table(data1, fin1, hs1, data2, fin2, hs2)


if __name__ == "__main__":
    main()
