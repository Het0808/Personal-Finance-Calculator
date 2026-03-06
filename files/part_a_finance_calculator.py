"""
Day 7 PM Take-Home Assignment — Part A
Personal Finance Calculator
IIT Gandhinagar · PG Diploma AI-ML
"""


def get_float_input(prompt: str, min_val: float = None, max_val: float = None) -> float:
    """Prompt the user for a float input and validate the range."""
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value < min_val:
                print(f"  ✗ Value must be >= {min_val}. Try again.")
                continue
            if max_val is not None and value > max_val:
                print(f"  ✗ Value must be <= {max_val}. Try again.")
                continue
            return value
        except ValueError:
            print("  ✗ Invalid input. Please enter a numeric value.")


def get_string_input(prompt: str) -> str:
    """Prompt the user for a non-empty string input."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ✗ Name cannot be empty. Try again.")


def format_inr(amount: float) -> str:
    """Format a float as Indian Rupee with Indian number system (lakhs/crores)."""
    is_negative = amount < 0
    amount = abs(amount)
    integer_part = int(amount)
    decimal_part = round((amount - integer_part) * 100)

    s = str(integer_part)
    # Indian formatting: last 3 digits, then groups of 2
    if len(s) <= 3:
        formatted = s
    else:
        formatted = s[-3:]
        s = s[:-3]
        while s:
            formatted = s[-2:] + "," + formatted
            s = s[:-2]

    result = f"₹{'-' if is_negative else ''}{formatted}.{decimal_part:02d}"
    return result


def collect_employee_data() -> dict:
    """Collect and validate all employee financial data from the user."""
    print("\n" + "═" * 44)
    print("       EMPLOYEE FINANCIAL DATA ENTRY")
    print("═" * 44)

    employee_name = get_string_input("Employee Name          : ")
    annual_salary = get_float_input(
        "Annual Salary (₹)      : ", min_val=0.01
    )
    tax_bracket_pct = get_float_input(
        "Tax Bracket (%)        : ", min_val=0.0, max_val=50.0
    )
    monthly_rent = get_float_input(
        "Monthly Rent (₹)       : ", min_val=0.01
    )
    savings_goal_pct = get_float_input(
        "Savings Goal (%)       : ", min_val=0.0, max_val=100.0
    )

    return {
        "employee_name": employee_name,
        "annual_salary": annual_salary,
        "tax_bracket_pct": tax_bracket_pct,
        "monthly_rent": monthly_rent,
        "savings_goal_pct": savings_goal_pct,
    }


def calculate_financials(data: dict) -> dict:
    """Calculate all financial figures from validated employee data."""
    annual_salary = data["annual_salary"]
    tax_bracket_pct = data["tax_bracket_pct"]
    monthly_rent = data["monthly_rent"]
    savings_goal_pct = data["savings_goal_pct"]

    monthly_gross = annual_salary / 12
    monthly_tax = monthly_gross * (tax_bracket_pct / 100)
    monthly_net = monthly_gross - monthly_tax
    rent_ratio = (monthly_rent / monthly_net) * 100 if monthly_net > 0 else 0
    monthly_savings = monthly_net * (savings_goal_pct / 100)
    disposable_income = monthly_net - monthly_rent - monthly_savings

    annual_tax = monthly_tax * 12
    annual_savings = monthly_savings * 12
    annual_rent = monthly_rent * 12

    return {
        "monthly_gross": monthly_gross,
        "monthly_tax": monthly_tax,
        "monthly_net": monthly_net,
        "rent_ratio": rent_ratio,
        "monthly_savings": monthly_savings,
        "disposable_income": disposable_income,
        "annual_tax": annual_tax,
        "annual_savings": annual_savings,
        "annual_rent": annual_rent,
    }


def print_financial_report(data: dict, financials: dict) -> None:
    """Print a professionally formatted financial summary report."""
    name = data["employee_name"]
    annual_salary = data["annual_salary"]
    tax_pct = data["tax_bracket_pct"]
    savings_pct = data["savings_goal_pct"]

    f = financials

    print("\n" + "═" * 44)
    print("         EMPLOYEE FINANCIAL SUMMARY")
    print("═" * 44)
    print(f"Employee           : {name}")
    print(f"Annual Salary      : {format_inr(annual_salary)}")
    print("─" * 44)
    print("Monthly Breakdown:")
    print(f"  Gross Salary     : {format_inr(f['monthly_gross']):>14}")
    print(f"  Tax ({tax_pct:.1f}%)       : {format_inr(f['monthly_tax']):>14}")
    print(f"  Net Salary       : {format_inr(f['monthly_net']):>14}")
    print(
        f"  Rent             : {format_inr(data['monthly_rent']):>14}"
        f"  ({f['rent_ratio']:.1f}% of net)"
    )
    print(f"  Savings ({savings_pct:.1f}%)    : {format_inr(f['monthly_savings']):>14}")
    print(f"  Disposable       : {format_inr(f['disposable_income']):>14}")
    print("─" * 44)
    print("Annual Projection:")
    print(f"  Total Tax        : {format_inr(f['annual_tax']):>14}")
    print(f"  Total Savings    : {format_inr(f['annual_savings']):>14}")
    print(f"  Total Rent       : {format_inr(f['annual_rent']):>14}")
    print("═" * 44)


def main():
    """Main entry point for the Personal Finance Calculator."""
    print("Welcome to the Personal Finance Calculator")
    data = collect_employee_data()
    financials = calculate_financials(data)
    print_financial_report(data, financials)


if __name__ == "__main__":
    main()
