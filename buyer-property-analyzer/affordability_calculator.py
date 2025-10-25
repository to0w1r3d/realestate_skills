"""
Buyer Affordability Calculator

Calculates debt-to-income ratios, maximum purchase price, monthly payment scenarios,
and provides detailed affordability analysis for home buyers.
"""

import math
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class BuyerProfile:
    """Represents a buyer's financial profile."""
    gross_monthly_income: float
    monthly_debts: float
    down_payment: float
    credit_score: int
    property_tax_rate: float = 0.012  # Annual rate (1.2% default)
    home_insurance_annual: float = 1200  # Annual cost
    hoa_monthly: float = 0
    pmi_rate: float = 0.005  # Annual PMI rate if down payment < 20%


class AffordabilityCalculator:
    """Calculates home affordability based on buyer financial profile."""

    # Industry standard DTI ratios
    MAX_FRONT_END_DTI = 0.28  # Housing expense ratio
    MAX_BACK_END_DTI = 0.43   # Total debt ratio (can go to 0.50 with excellent credit)

    # Interest rate tiers based on credit score (approximate)
    INTEREST_RATE_MAP = {
        760: 0.065,   # Excellent credit
        700: 0.0675,  # Good credit
        680: 0.07,    # Fair credit
        660: 0.0725,  # Below average
        640: 0.0775,  # Poor credit
        620: 0.085,   # Very poor credit
    }

    def __init__(self, buyer: BuyerProfile):
        """
        Initialize calculator with buyer profile.

        Args:
            buyer: BuyerProfile object with financial information
        """
        self.buyer = buyer
        self.interest_rate = self._get_interest_rate()

    def _get_interest_rate(self) -> float:
        """
        Determine interest rate based on credit score.

        Returns:
            Annual interest rate as decimal
        """
        for score_threshold, rate in sorted(self.INTEREST_RATE_MAP.items(), reverse=True):
            if self.buyer.credit_score >= score_threshold:
                return rate
        return 0.095  # Default high rate for scores below 620

    def calculate_monthly_payment(
        self,
        loan_amount: float,
        include_taxes_insurance: bool = True
    ) -> Dict[str, float]:
        """
        Calculate monthly payment with PITI breakdown.

        Args:
            loan_amount: Principal loan amount
            include_taxes_insurance: Whether to include taxes and insurance

        Returns:
            Dictionary with payment breakdown
        """
        # Monthly interest rate
        monthly_rate = self.interest_rate / 12
        # Number of payments (30-year mortgage)
        n_payments = 360

        # Principal and Interest (P&I) using mortgage formula
        if monthly_rate > 0:
            principal_interest = loan_amount * (
                monthly_rate * (1 + monthly_rate) ** n_payments
            ) / ((1 + monthly_rate) ** n_payments - 1)
        else:
            principal_interest = loan_amount / n_payments

        payment_breakdown = {
            'principal_interest': round(principal_interest, 2),
            'property_tax': 0,
            'home_insurance': 0,
            'hoa': 0,
            'pmi': 0,
            'total_monthly': 0
        }

        if include_taxes_insurance:
            # Calculate purchase price from loan amount
            purchase_price = loan_amount + self.buyer.down_payment

            # Property tax (monthly)
            payment_breakdown['property_tax'] = round(
                (purchase_price * self.buyer.property_tax_rate) / 12, 2
            )

            # Home insurance (monthly)
            payment_breakdown['home_insurance'] = round(
                self.buyer.home_insurance_annual / 12, 2
            )

            # HOA
            payment_breakdown['hoa'] = round(self.buyer.hoa_monthly, 2)

            # PMI (if down payment < 20%)
            down_payment_percent = self.buyer.down_payment / purchase_price
            if down_payment_percent < 0.20:
                payment_breakdown['pmi'] = round(
                    (loan_amount * self.buyer.pmi_rate) / 12, 2
                )

        # Total
        payment_breakdown['total_monthly'] = round(sum(payment_breakdown.values()), 2)

        return payment_breakdown

    def calculate_dti_ratios(self, monthly_housing_payment: float) -> Dict[str, float]:
        """
        Calculate front-end and back-end DTI ratios.

        Args:
            monthly_housing_payment: Total monthly housing payment (PITI)

        Returns:
            Dictionary with DTI calculations
        """
        front_end_dti = monthly_housing_payment / self.buyer.gross_monthly_income
        back_end_dti = (
            monthly_housing_payment + self.buyer.monthly_debts
        ) / self.buyer.gross_monthly_income

        return {
            'front_end_dti': round(front_end_dti, 4),
            'front_end_percentage': round(front_end_dti * 100, 2),
            'back_end_dti': round(back_end_dti, 4),
            'back_end_percentage': round(back_end_dti * 100, 2),
            'monthly_housing_payment': round(monthly_housing_payment, 2),
            'monthly_income': round(self.buyer.gross_monthly_income, 2),
            'monthly_debts': round(self.buyer.monthly_debts, 2)
        }

    def calculate_max_purchase_price(self) -> Dict[str, float]:
        """
        Calculate maximum affordable purchase price based on DTI limits.

        Returns:
            Dictionary with maximum prices and qualifying details
        """
        # Adjust back-end DTI for excellent credit
        max_back_dti = 0.50 if self.buyer.credit_score >= 740 else self.MAX_BACK_END_DTI

        # Maximum monthly payment based on front-end ratio
        max_payment_front = self.buyer.gross_monthly_income * self.MAX_FRONT_END_DTI

        # Maximum monthly payment based on back-end ratio
        max_payment_back = (
            self.buyer.gross_monthly_income * max_back_dti
        ) - self.buyer.monthly_debts

        # Use the more conservative limit
        max_monthly_payment = min(max_payment_front, max_payment_back)

        # Work backwards to find max purchase price
        # Start with an estimate and iterate
        max_price = self._iterate_max_price(max_monthly_payment)

        return {
            'max_purchase_price': round(max_price, 2),
            'max_monthly_payment': round(max_monthly_payment, 2),
            'down_payment': round(self.buyer.down_payment, 2),
            'loan_amount': round(max_price - self.buyer.down_payment, 2),
            'limiting_factor': 'front_end_dti' if max_payment_front < max_payment_back else 'back_end_dti',
            'interest_rate': round(self.interest_rate * 100, 3)
        }

    def _iterate_max_price(self, target_payment: float) -> float:
        """
        Iterate to find maximum purchase price for target payment.

        Args:
            target_payment: Target monthly payment amount

        Returns:
            Maximum purchase price
        """
        # Initial estimate
        loan_amount_estimate = target_payment * 200  # Rough multiplier

        for _ in range(20):  # Iterate to converge
            purchase_price = loan_amount_estimate + self.buyer.down_payment

            # Store original values
            original_tax_rate = self.buyer.property_tax_rate
            original_hoa = self.buyer.hoa_monthly

            # Calculate payment for this loan amount
            payment = self.calculate_monthly_payment(loan_amount_estimate, True)

            # Check if we're close enough
            if abs(payment['total_monthly'] - target_payment) < 10:
                return purchase_price

            # Adjust estimate
            if payment['total_monthly'] > target_payment:
                loan_amount_estimate *= 0.95
            else:
                loan_amount_estimate *= 1.05

        return purchase_price

    def generate_payment_scenarios(
        self,
        price_points: List[float]
    ) -> List[Dict[str, any]]:
        """
        Generate payment scenarios for multiple price points.

        Args:
            price_points: List of purchase prices to analyze

        Returns:
            List of scenario dictionaries with payment and DTI info
        """
        scenarios = []

        for price in price_points:
            loan_amount = price - self.buyer.down_payment

            if loan_amount <= 0:
                continue  # Skip if down payment exceeds price

            payment = self.calculate_monthly_payment(loan_amount, True)
            dti = self.calculate_dti_ratios(payment['total_monthly'])

            # Determine if this qualifies
            qualifies = (
                dti['front_end_dti'] <= self.MAX_FRONT_END_DTI and
                dti['back_end_dti'] <= (0.50 if self.buyer.credit_score >= 740 else self.MAX_BACK_END_DTI)
            )

            scenarios.append({
                'purchase_price': round(price, 2),
                'down_payment': round(self.buyer.down_payment, 2),
                'down_payment_percentage': round((self.buyer.down_payment / price) * 100, 2),
                'loan_amount': round(loan_amount, 2),
                'payment_breakdown': payment,
                'dti_ratios': dti,
                'qualifies': qualifies,
                'interest_rate_percentage': round(self.interest_rate * 100, 3)
            })

        return scenarios


def main():
    """Example usage of the AffordabilityCalculator."""

    # Example buyer profile
    buyer = BuyerProfile(
        gross_monthly_income=12000,
        monthly_debts=400,
        down_payment=60000,
        credit_score=740,
        property_tax_rate=0.012,
        home_insurance_annual=1200,
        hoa_monthly=0
    )

    calc = AffordabilityCalculator(buyer)

    # Calculate maximum affordable price
    print("=== MAXIMUM AFFORDABILITY ===")
    max_price_info = calc.calculate_max_purchase_price()
    print(f"Maximum Purchase Price: ${max_price_info['max_purchase_price']:,.2f}")
    print(f"Maximum Monthly Payment: ${max_price_info['max_monthly_payment']:,.2f}")
    print(f"Loan Amount: ${max_price_info['loan_amount']:,.2f}")
    print(f"Interest Rate: {max_price_info['interest_rate']}%")
    print(f"Limiting Factor: {max_price_info['limiting_factor']}")
    print()

    # Payment scenarios
    print("=== PAYMENT SCENARIOS ===")
    scenarios = calc.generate_payment_scenarios([350000, 400000, 450000, 500000])

    for scenario in scenarios:
        print(f"\nPurchase Price: ${scenario['purchase_price']:,.2f}")
        print(f"  Down Payment: ${scenario['down_payment']:,.2f} ({scenario['down_payment_percentage']}%)")
        print(f"  Loan Amount: ${scenario['loan_amount']:,.2f}")
        print(f"  Monthly Payment: ${scenario['payment_breakdown']['total_monthly']:,.2f}")
        print(f"    - P&I: ${scenario['payment_breakdown']['principal_interest']:,.2f}")
        print(f"    - Property Tax: ${scenario['payment_breakdown']['property_tax']:,.2f}")
        print(f"    - Insurance: ${scenario['payment_breakdown']['home_insurance']:,.2f}")
        print(f"    - PMI: ${scenario['payment_breakdown']['pmi']:,.2f}")
        print(f"  Front-End DTI: {scenario['dti_ratios']['front_end_percentage']}%")
        print(f"  Back-End DTI: {scenario['dti_ratios']['back_end_percentage']}%")
        print(f"  Qualifies: {'✓ Yes' if scenario['qualifies'] else '✗ No'}")


if __name__ == "__main__":
    main()
