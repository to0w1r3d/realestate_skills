"""
Investment Property Analyzer

Calculates comprehensive investment metrics for rental properties including
cash flow, ROI, cap rate, cash-on-cash return, and long-term wealth building projections.
"""

from typing import Dict, List
from dataclasses import dataclass
import math


@dataclass
class PropertyInvestment:
    """Represents an investment property with all financial details."""
    # Purchase details
    purchase_price: float
    closing_costs: float = 0  # Additional costs beyond purchase price
    repair_costs: float = 0  # Initial repairs/renovations

    # Financing
    down_payment_percent: float = 0.20  # 20% default
    interest_rate: float = 0.07  # 7% default
    loan_term_years: int = 30

    # Income
    monthly_rent: float = 0
    other_monthly_income: float = 0  # Laundry, parking, storage, etc.

    # Operating expenses (annual)
    property_tax_annual: float = 0
    insurance_annual: float = 0
    hoa_annual: float = 0
    utilities_annual: float = 0  # If owner pays
    property_management_percent: float = 0.10  # 10% default
    maintenance_percent: float = 0.10  # 10% of gross rent
    vacancy_percent: float = 0.05  # 5% default

    # Appreciation assumptions
    annual_appreciation_rate: float = 0.03  # 3% default
    annual_rent_growth_rate: float = 0.02  # 2% default


class InvestmentAnalyzer:
    """Analyzes investment property returns and cash flow."""

    def __init__(self, property_investment: PropertyInvestment):
        """
        Initialize analyzer with property investment details.

        Args:
            property_investment: PropertyInvestment object with all details
        """
        self.prop = property_investment

        # Calculate derived values
        self.down_payment = self.prop.purchase_price * self.prop.down_payment_percent
        self.loan_amount = self.prop.purchase_price - self.down_payment
        self.total_cash_invested = (
            self.down_payment +
            self.prop.closing_costs +
            self.prop.repair_costs
        )

    def calculate_monthly_mortgage_payment(self) -> float:
        """
        Calculate monthly principal and interest payment.

        Returns:
            Monthly mortgage payment (P&I only)
        """
        if self.loan_amount <= 0:
            return 0

        monthly_rate = self.prop.interest_rate / 12
        n_payments = self.prop.loan_term_years * 12

        if monthly_rate > 0:
            payment = self.loan_amount * (
                monthly_rate * (1 + monthly_rate) ** n_payments
            ) / ((1 + monthly_rate) ** n_payments - 1)
        else:
            payment = self.loan_amount / n_payments

        return round(payment, 2)

    def calculate_monthly_cash_flow(self) -> Dict[str, float]:
        """
        Calculate detailed monthly cash flow statement.

        Returns:
            Dictionary with income, expenses, and net cash flow
        """
        # Income
        gross_monthly_rent = self.prop.monthly_rent + self.prop.other_monthly_income
        vacancy_loss = gross_monthly_rent * self.prop.vacancy_percent
        effective_monthly_income = gross_monthly_rent - vacancy_loss

        # Expenses
        mortgage_payment = self.calculate_monthly_mortgage_payment()
        property_tax_monthly = self.prop.property_tax_annual / 12
        insurance_monthly = self.prop.insurance_annual / 12
        hoa_monthly = self.prop.hoa_annual / 12
        utilities_monthly = self.prop.utilities_annual / 12

        # Variable expenses (based on gross rent)
        property_management = gross_monthly_rent * self.prop.property_management_percent
        maintenance = gross_monthly_rent * self.prop.maintenance_percent

        total_expenses = (
            mortgage_payment +
            property_tax_monthly +
            insurance_monthly +
            hoa_monthly +
            utilities_monthly +
            property_management +
            maintenance
        )

        net_cash_flow = effective_monthly_income - total_expenses

        return {
            'gross_rent': round(gross_monthly_rent, 2),
            'vacancy_loss': round(vacancy_loss, 2),
            'effective_income': round(effective_monthly_income, 2),
            'mortgage_payment': round(mortgage_payment, 2),
            'property_tax': round(property_tax_monthly, 2),
            'insurance': round(insurance_monthly, 2),
            'hoa': round(hoa_monthly, 2),
            'utilities': round(utilities_monthly, 2),
            'property_management': round(property_management, 2),
            'maintenance': round(maintenance, 2),
            'total_expenses': round(total_expenses, 2),
            'net_cash_flow': round(net_cash_flow, 2)
        }

    def calculate_cap_rate(self) -> float:
        """
        Calculate capitalization rate (NOI / Purchase Price).

        Returns:
            Cap rate as decimal (e.g., 0.08 for 8%)
        """
        annual_noi = self.calculate_noi()
        if self.prop.purchase_price <= 0:
            return 0

        cap_rate = annual_noi / self.prop.purchase_price
        return round(cap_rate, 4)

    def calculate_noi(self) -> float:
        """
        Calculate annual Net Operating Income (before debt service).

        Returns:
            Annual NOI
        """
        cash_flow = self.calculate_monthly_cash_flow()

        # Annual income
        annual_income = cash_flow['effective_income'] * 12

        # Annual operating expenses (excluding mortgage)
        annual_operating_expenses = (
            cash_flow['property_tax'] * 12 +
            cash_flow['insurance'] * 12 +
            cash_flow['hoa'] * 12 +
            cash_flow['utilities'] * 12 +
            cash_flow['property_management'] * 12 +
            cash_flow['maintenance'] * 12
        )

        noi = annual_income - annual_operating_expenses
        return round(noi, 2)

    def calculate_cash_on_cash_return(self) -> float:
        """
        Calculate cash-on-cash return (annual cash flow / total cash invested).

        Returns:
            Cash-on-cash return as decimal (e.g., 0.12 for 12%)
        """
        cash_flow = self.calculate_monthly_cash_flow()
        annual_cash_flow = cash_flow['net_cash_flow'] * 12

        if self.total_cash_invested <= 0:
            return 0

        coc_return = annual_cash_flow / self.total_cash_invested
        return round(coc_return, 4)

    def calculate_total_roi(self, years: int = 1) -> float:
        """
        Calculate total return on investment over specified years.

        Args:
            years: Number of years to project

        Returns:
            Total ROI as decimal
        """
        # Annual cash flow
        cash_flow = self.calculate_monthly_cash_flow()
        annual_cash_flow = cash_flow['net_cash_flow'] * 12

        # Appreciation gain
        future_value = self.prop.purchase_price * (
            (1 + self.prop.annual_appreciation_rate) ** years
        )
        appreciation_gain = future_value - self.prop.purchase_price

        # Loan paydown (equity gained)
        equity_from_paydown = self.calculate_loan_paydown(years)

        # Total gain
        total_gain = (annual_cash_flow * years) + appreciation_gain + equity_from_paydown

        if self.total_cash_invested <= 0:
            return 0

        total_roi = total_gain / self.total_cash_invested
        return round(total_roi, 4)

    def calculate_loan_paydown(self, years: int) -> float:
        """
        Calculate equity gained from loan principal paydown.

        Args:
            years: Number of years

        Returns:
            Equity gained from principal reduction
        """
        if self.loan_amount <= 0:
            return 0

        monthly_payment = self.calculate_monthly_mortgage_payment()
        monthly_rate = self.prop.interest_rate / 12
        n_payments_total = self.prop.loan_term_years * 12
        n_payments_made = years * 12

        # Calculate remaining balance after n payments
        if monthly_rate > 0:
            remaining_balance = self.loan_amount * (
                ((1 + monthly_rate) ** n_payments_total -
                 (1 + monthly_rate) ** n_payments_made) /
                ((1 + monthly_rate) ** n_payments_total - 1)
            )
        else:
            remaining_balance = self.loan_amount - (monthly_payment * n_payments_made)

        principal_paid = self.loan_amount - remaining_balance
        return round(principal_paid, 2)

    def evaluate_investment_rules(self) -> Dict[str, any]:
        """
        Evaluate property against common investment rules.

        Returns:
            Dictionary with rule evaluations
        """
        # 1% Rule: Monthly rent should be >= 1% of purchase price
        one_percent_threshold = self.prop.purchase_price * 0.01
        passes_one_percent = self.prop.monthly_rent >= one_percent_threshold

        # 50% Rule: Operating expenses should be ~50% of gross rent
        cash_flow = self.calculate_monthly_cash_flow()
        operating_expenses = (
            cash_flow['total_expenses'] - cash_flow['mortgage_payment']
        )
        expense_ratio = (
            operating_expenses / cash_flow['gross_rent']
            if cash_flow['gross_rent'] > 0 else 0
        )

        # Cash-on-cash return threshold (typically want 8%+)
        coc_return = self.calculate_cash_on_cash_return()
        passes_coc_threshold = coc_return >= 0.08

        # Cap rate threshold (typically want 6%+)
        cap_rate = self.calculate_cap_rate()
        passes_cap_rate_threshold = cap_rate >= 0.06

        return {
            'one_percent_rule': {
                'passes': passes_one_percent,
                'required': round(one_percent_threshold, 2),
                'actual': round(self.prop.monthly_rent, 2),
                'description': 'Monthly rent should be ≥ 1% of purchase price'
            },
            'fifty_percent_rule': {
                'expense_ratio': round(expense_ratio, 2),
                'description': 'Operating expenses typically ~50% of gross rent',
                'status': 'Normal' if 0.40 <= expense_ratio <= 0.60 else 'Review'
            },
            'cash_on_cash_return': {
                'passes': passes_coc_threshold,
                'threshold': 0.08,
                'actual': round(coc_return, 4),
                'description': 'CoC return should be ≥ 8% for good cash flow'
            },
            'cap_rate': {
                'passes': passes_cap_rate_threshold,
                'threshold': 0.06,
                'actual': round(cap_rate, 4),
                'description': 'Cap rate should be ≥ 6% for good value'
            }
        }

    def project_multi_year_returns(self, years: int = 10) -> List[Dict[str, float]]:
        """
        Project returns year by year with appreciation and rent growth.

        Args:
            years: Number of years to project

        Returns:
            List of dictionaries with year-by-year projections
        """
        projections = []

        current_rent = self.prop.monthly_rent
        current_value = self.prop.purchase_price

        for year in range(1, years + 1):
            # Rent for this year
            year_rent = current_rent * ((1 + self.prop.annual_rent_growth_rate) ** year)

            # Update property with new rent for calculation
            temp_prop = PropertyInvestment(
                purchase_price=self.prop.purchase_price,
                closing_costs=self.prop.closing_costs,
                repair_costs=self.prop.repair_costs,
                down_payment_percent=self.prop.down_payment_percent,
                interest_rate=self.prop.interest_rate,
                loan_term_years=self.prop.loan_term_years,
                monthly_rent=year_rent / 12,  # Convert annual to monthly
                other_monthly_income=self.prop.other_monthly_income,
                property_tax_annual=self.prop.property_tax_annual,
                insurance_annual=self.prop.insurance_annual,
                hoa_annual=self.prop.hoa_annual,
                utilities_annual=self.prop.utilities_annual,
                property_management_percent=self.prop.property_management_percent,
                maintenance_percent=self.prop.maintenance_percent,
                vacancy_percent=self.prop.vacancy_percent,
                annual_appreciation_rate=self.prop.annual_appreciation_rate,
                annual_rent_growth_rate=self.prop.annual_rent_growth_rate
            )

            temp_analyzer = InvestmentAnalyzer(temp_prop)
            year_cash_flow = temp_analyzer.calculate_monthly_cash_flow()

            # Property value this year
            year_value = current_value * ((1 + self.prop.annual_appreciation_rate) ** year)

            # Loan balance
            loan_balance = self.loan_amount - self.calculate_loan_paydown(year)

            # Equity
            total_equity = year_value - loan_balance

            projections.append({
                'year': year,
                'monthly_rent': round(year_rent / 12, 2),
                'annual_rent': round(year_rent, 2),
                'monthly_cash_flow': round(year_cash_flow['net_cash_flow'], 2),
                'annual_cash_flow': round(year_cash_flow['net_cash_flow'] * 12, 2),
                'property_value': round(year_value, 2),
                'loan_balance': round(loan_balance, 2),
                'total_equity': round(total_equity, 2),
                'cumulative_cash_flow': round(
                    year_cash_flow['net_cash_flow'] * 12 * year, 2
                )
            })

        return projections

    def calculate_exit_scenario(self, years: int) -> Dict[str, float]:
        """
        Calculate proceeds from selling property after specified years.

        Args:
            years: Years held before sale

        Returns:
            Dictionary with sale proceeds and total return
        """
        # Future property value
        future_value = self.prop.purchase_price * (
            (1 + self.prop.annual_appreciation_rate) ** years
        )

        # Loan balance at sale
        loan_balance = self.loan_amount - self.calculate_loan_paydown(years)

        # Selling costs (assume 8% for commission and closing)
        selling_costs = future_value * 0.08

        # Net proceeds
        net_proceeds = future_value - loan_balance - selling_costs

        # Total cash flow received over holding period
        cash_flow = self.calculate_monthly_cash_flow()
        total_cash_flow = cash_flow['net_cash_flow'] * 12 * years

        # Total return
        total_return = net_proceeds + total_cash_flow - self.total_cash_invested

        # ROI
        roi = total_return / self.total_cash_invested if self.total_cash_invested > 0 else 0

        # Annualized return
        annualized_return = ((1 + roi) ** (1 / years)) - 1 if years > 0 and roi > -1 else 0

        return {
            'years_held': years,
            'future_value': round(future_value, 2),
            'loan_balance': round(loan_balance, 2),
            'selling_costs': round(selling_costs, 2),
            'net_proceeds': round(net_proceeds, 2),
            'total_cash_flow_received': round(total_cash_flow, 2),
            'total_cash_invested': round(self.total_cash_invested, 2),
            'total_return': round(total_return, 2),
            'roi': round(roi, 4),
            'annualized_return': round(annualized_return, 4)
        }

    def generate_investment_summary(self) -> Dict[str, any]:
        """
        Generate comprehensive investment analysis summary.

        Returns:
            Dictionary with all key investment metrics
        """
        cash_flow = self.calculate_monthly_cash_flow()
        cap_rate = self.calculate_cap_rate()
        coc_return = self.calculate_cash_on_cash_return()
        noi = self.calculate_noi()
        rules = self.evaluate_investment_rules()

        return {
            'purchase_details': {
                'purchase_price': round(self.prop.purchase_price, 2),
                'down_payment': round(self.down_payment, 2),
                'down_payment_percent': round(self.prop.down_payment_percent * 100, 2),
                'loan_amount': round(self.loan_amount, 2),
                'closing_costs': round(self.prop.closing_costs, 2),
                'repair_costs': round(self.prop.repair_costs, 2),
                'total_cash_invested': round(self.total_cash_invested, 2)
            },
            'financing': {
                'interest_rate': round(self.prop.interest_rate * 100, 2),
                'loan_term_years': self.prop.loan_term_years,
                'monthly_payment': cash_flow['mortgage_payment']
            },
            'monthly_cash_flow': cash_flow,
            'annual_metrics': {
                'annual_noi': round(noi, 2),
                'annual_cash_flow': round(cash_flow['net_cash_flow'] * 12, 2),
                'cap_rate': round(cap_rate * 100, 2),
                'cap_rate_decimal': cap_rate,
                'cash_on_cash_return': round(coc_return * 100, 2),
                'cash_on_cash_decimal': coc_return
            },
            'investment_rules': rules,
            'recommendation': self._generate_recommendation(rules, coc_return, cap_rate)
        }

    def _generate_recommendation(
        self,
        rules: Dict,
        coc_return: float,
        cap_rate: float
    ) -> str:
        """Generate investment recommendation based on metrics."""
        if coc_return >= 0.12 and cap_rate >= 0.08:
            return "Excellent - Strong cash flow and value. Highly recommended."
        elif coc_return >= 0.08 and cap_rate >= 0.06:
            return "Good - Meets investment criteria. Solid opportunity."
        elif coc_return >= 0.05 or cap_rate >= 0.05:
            return "Fair - Marginal returns. Consider negotiating lower price."
        else:
            return "Poor - Does not meet minimum return thresholds. Pass on this deal."


def main():
    """Example usage of the InvestmentAnalyzer."""

    # Example investment property
    property_investment = PropertyInvestment(
        purchase_price=350000,
        closing_costs=7000,
        repair_costs=5000,
        down_payment_percent=0.25,
        interest_rate=0.07,
        loan_term_years=30,
        monthly_rent=2200,
        other_monthly_income=50,
        property_tax_annual=4200,
        insurance_annual=1500,
        hoa_annual=0,
        utilities_annual=0,
        property_management_percent=0.10,
        maintenance_percent=0.10,
        vacancy_percent=0.05,
        annual_appreciation_rate=0.03,
        annual_rent_growth_rate=0.02
    )

    analyzer = InvestmentAnalyzer(property_investment)

    # Generate summary
    summary = analyzer.generate_investment_summary()

    print("=== INVESTMENT PROPERTY ANALYSIS ===\n")

    print("PURCHASE DETAILS:")
    pd = summary['purchase_details']
    print(f"  Purchase Price: ${pd['purchase_price']:,.0f}")
    print(f"  Down Payment: ${pd['down_payment']:,.0f} ({pd['down_payment_percent']}%)")
    print(f"  Loan Amount: ${pd['loan_amount']:,.0f}")
    print(f"  Closing Costs: ${pd['closing_costs']:,.0f}")
    print(f"  Repair Costs: ${pd['repair_costs']:,.0f}")
    print(f"  Total Cash Invested: ${pd['total_cash_invested']:,.0f}")

    print("\nFINANCING:")
    fin = summary['financing']
    print(f"  Interest Rate: {fin['interest_rate']}%")
    print(f"  Loan Term: {fin['loan_term_years']} years")
    print(f"  Monthly Payment (P&I): ${fin['monthly_payment']:,.2f}")

    print("\nMONTHLY CASH FLOW:")
    cf = summary['monthly_cash_flow']
    print(f"  Gross Rent: ${cf['gross_rent']:,.2f}")
    print(f"  Vacancy Loss: -${cf['vacancy_loss']:,.2f}")
    print(f"  Effective Income: ${cf['effective_income']:,.2f}")
    print(f"  Expenses:")
    print(f"    - Mortgage: ${cf['mortgage_payment']:,.2f}")
    print(f"    - Property Tax: ${cf['property_tax']:,.2f}")
    print(f"    - Insurance: ${cf['insurance']:,.2f}")
    print(f"    - Management: ${cf['property_management']:,.2f}")
    print(f"    - Maintenance: ${cf['maintenance']:,.2f}")
    print(f"  Total Expenses: ${cf['total_expenses']:,.2f}")
    print(f"  NET CASH FLOW: ${cf['net_cash_flow']:,.2f}")

    print("\nANNUAL METRICS:")
    am = summary['annual_metrics']
    print(f"  Annual NOI: ${am['annual_noi']:,.2f}")
    print(f"  Annual Cash Flow: ${am['annual_cash_flow']:,.2f}")
    print(f"  Cap Rate: {am['cap_rate']}%")
    print(f"  Cash-on-Cash Return: {am['cash_on_cash_return']}%")

    print("\nINVESTMENT RULES:")
    for rule_name, rule_data in summary['investment_rules'].items():
        print(f"  {rule_name.replace('_', ' ').title()}:")
        if 'passes' in rule_data:
            status = "✓ PASS" if rule_data['passes'] else "✗ FAIL"
            print(f"    {status} - {rule_data['description']}")
        else:
            print(f"    {rule_data['description']}")

    print(f"\nRECOMMENDATION: {summary['recommendation']}")

    # 10-year exit scenario
    print("\n=== 10-YEAR EXIT SCENARIO ===")
    exit_10yr = analyzer.calculate_exit_scenario(10)
    print(f"Property Value: ${exit_10yr['future_value']:,.0f}")
    print(f"Loan Balance: ${exit_10yr['loan_balance']:,.0f}")
    print(f"Selling Costs: ${exit_10yr['selling_costs']:,.0f}")
    print(f"Net Proceeds: ${exit_10yr['net_proceeds']:,.0f}")
    print(f"Total Cash Flow Received: ${exit_10yr['total_cash_flow_received']:,.0f}")
    print(f"Total Return: ${exit_10yr['total_return']:,.0f}")
    print(f"ROI: {exit_10yr['roi'] * 100:.2f}%")
    print(f"Annualized Return: {exit_10yr['annualized_return'] * 100:.2f}%")


if __name__ == "__main__":
    main()
