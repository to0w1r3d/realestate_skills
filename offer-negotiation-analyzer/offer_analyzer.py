"""
Offer Negotiation Analyzer

Analyzes real estate offers, calculates net proceeds, compares multiple offers,
assesses risk, and provides strategic counteroffer recommendations.
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum


class LoanType(Enum):
    """Types of buyer financing."""
    CASH = "cash"
    CONVENTIONAL = "conventional"
    FHA = "fha"
    VA = "va"
    USDA = "usda"
    OTHER = "other"


@dataclass
class Offer:
    """Represents a purchase offer with all terms."""
    offer_id: str
    purchase_price: float
    earnest_money: float
    down_payment_percent: float
    loan_type: LoanType

    # Contingencies (days, 0 = waived)
    inspection_period_days: int
    appraisal_contingency: bool
    financing_contingency: bool
    home_sale_contingency: bool

    # Timeline
    closing_days: int
    offer_expiration_hours: int

    # Concessions requested
    seller_closing_cost_credit: float
    repair_credit: float
    other_concessions: float

    # Buyer strength indicators
    pre_approval_quality: str  # "strong", "standard", "weak", "none"
    proof_of_funds: bool
    lender_reputation: str  # "excellent", "good", "average", "unknown"

    # Additional terms
    escalation_clause: bool = False
    escalation_cap: float = 0
    as_is_clause: bool = False
    quick_close_bonus: float = 0


class OfferAnalyzer:
    """Analyzes and compares real estate offers."""

    # Scoring weights for different offer components
    SCORING_WEIGHTS = {
        'price': 0.35,
        'buyer_strength': 0.25,
        'contingency_risk': 0.20,
        'timeline_fit': 0.10,
        'concessions': 0.10
    }

    # Risk scores for different loan types (1-10, 10 = lowest risk)
    LOAN_TYPE_RISK_SCORES = {
        LoanType.CASH: 10,
        LoanType.CONVENTIONAL: 8,
        LoanType.VA: 7,
        LoanType.USDA: 6,
        LoanType.FHA: 5,
        LoanType.OTHER: 4
    }

    def __init__(
        self,
        list_price: float,
        days_on_market: int,
        seller_closing_costs_percent: float = 0.06
    ):
        """
        Initialize offer analyzer.

        Args:
            list_price: Original listing price
            days_on_market: How long property has been listed
            seller_closing_costs_percent: Typical seller closing costs (default 6%)
        """
        self.list_price = list_price
        self.days_on_market = days_on_market
        self.seller_closing_costs_percent = seller_closing_costs_percent

    def calculate_net_proceeds(self, offer: Offer) -> Dict[str, float]:
        """
        Calculate seller's net proceeds after all costs.

        Args:
            offer: Offer object with terms

        Returns:
            Dictionary with detailed cost breakdown
        """
        # Gross sale price
        gross_price = offer.purchase_price

        # Commission (typically 5-6% split between agents)
        commission = gross_price * self.seller_closing_costs_percent

        # Seller concessions
        total_concessions = (
            offer.seller_closing_cost_credit +
            offer.repair_credit +
            offer.other_concessions
        )

        # Typical seller closing costs (title, escrow, etc.)
        # Usually 1-2% beyond commission
        other_closing_costs = gross_price * 0.015

        # Total deductions
        total_costs = commission + total_concessions + other_closing_costs

        # Net proceeds
        net_proceeds = gross_price - total_costs

        # Net as percentage of list price
        net_as_percent_of_list = (net_proceeds / self.list_price * 100) if self.list_price > 0 else 0

        return {
            'gross_sale_price': round(gross_price, 2),
            'commission': round(commission, 2),
            'seller_concessions': round(total_concessions, 2),
            'other_closing_costs': round(other_closing_costs, 2),
            'total_costs': round(total_costs, 2),
            'net_proceeds': round(net_proceeds, 2),
            'net_as_percent_of_list': round(net_as_percent_of_list, 2)
        }

    def score_offer(self, offer: Offer, seller_timeline_days: int = 45) -> Dict[str, any]:
        """
        Score offer on multiple dimensions with weighted total.

        Args:
            offer: Offer to evaluate
            seller_timeline_days: Seller's ideal closing timeline

        Returns:
            Dictionary with component scores and total
        """
        # Price score (relative to list price)
        price_ratio = offer.purchase_price / self.list_price
        if price_ratio >= 1.0:
            price_score = 100
        elif price_ratio >= 0.98:
            price_score = 90
        elif price_ratio >= 0.95:
            price_score = 80
        elif price_ratio >= 0.92:
            price_score = 70
        elif price_ratio >= 0.90:
            price_score = 60
        else:
            price_score = max(0, 50 - ((1.0 - price_ratio) * 100))

        # Buyer strength score
        buyer_strength_score = self._score_buyer_strength(offer)

        # Contingency risk score (lower risk = higher score)
        contingency_score = self._score_contingencies(offer)

        # Timeline fit score
        timeline_score = self._score_timeline(offer, seller_timeline_days)

        # Concessions score (lower concessions = higher score)
        concessions_score = self._score_concessions(offer)

        # Weighted total score
        total_score = (
            price_score * self.SCORING_WEIGHTS['price'] +
            buyer_strength_score * self.SCORING_WEIGHTS['buyer_strength'] +
            contingency_score * self.SCORING_WEIGHTS['contingency_risk'] +
            timeline_score * self.SCORING_WEIGHTS['timeline_fit'] +
            concessions_score * self.SCORING_WEIGHTS['concessions']
        )

        return {
            'offer_id': offer.offer_id,
            'total_score': round(total_score, 1),
            'component_scores': {
                'price_score': round(price_score, 1),
                'buyer_strength_score': round(buyer_strength_score, 1),
                'contingency_score': round(contingency_score, 1),
                'timeline_score': round(timeline_score, 1),
                'concessions_score': round(concessions_score, 1)
            },
            'grade': self._score_to_grade(total_score),
            'recommendation': self._generate_recommendation(total_score, offer)
        }

    def _score_buyer_strength(self, offer: Offer) -> float:
        """Score buyer financial strength (0-100)."""
        score = 0

        # Down payment (higher is better)
        if offer.loan_type == LoanType.CASH:
            score += 40
        elif offer.down_payment_percent >= 0.20:
            score += 30
        elif offer.down_payment_percent >= 0.10:
            score += 20
        else:
            score += 10

        # Loan type risk
        loan_risk_score = self.LOAN_TYPE_RISK_SCORES.get(offer.loan_type, 5)
        score += (loan_risk_score * 3)  # Scale to 30 points max

        # Pre-approval quality
        pre_approval_scores = {
            "strong": 20,
            "standard": 15,
            "weak": 8,
            "none": 0
        }
        score += pre_approval_scores.get(offer.pre_approval_quality, 10)

        # Proof of funds
        if offer.proof_of_funds:
            score += 10

        return min(100, score)

    def _score_contingencies(self, offer: Offer) -> float:
        """Score contingency risk (0-100, higher = less risk)."""
        score = 100

        # Inspection contingency (longer period = more risk)
        if offer.inspection_period_days == 0:
            score -= 0  # Waived = no deduction
        elif offer.inspection_period_days <= 7:
            score -= 5
        elif offer.inspection_period_days <= 10:
            score -= 10
        elif offer.inspection_period_days <= 14:
            score -= 15
        else:
            score -= 20

        # Appraisal contingency
        if offer.appraisal_contingency:
            score -= 15

        # Financing contingency
        if offer.financing_contingency:
            score -= 15

        # Home sale contingency (highest risk)
        if offer.home_sale_contingency:
            score -= 30

        # As-is clause (positive)
        if offer.as_is_clause:
            score += 10

        return max(0, min(100, score))

    def _score_timeline(self, offer: Offer, seller_timeline_days: int) -> float:
        """Score timeline fit with seller needs (0-100)."""
        timeline_diff = abs(offer.closing_days - seller_timeline_days)

        if timeline_diff == 0:
            score = 100
        elif timeline_diff <= 7:
            score = 90
        elif timeline_diff <= 14:
            score = 80
        elif timeline_diff <= 21:
            score = 70
        elif timeline_diff <= 30:
            score = 60
        else:
            score = 50

        # Bonus for quick close if seller wants fast close
        if offer.quick_close_bonus > 0 and seller_timeline_days < 30:
            score += 10

        return min(100, score)

    def _score_concessions(self, offer: Offer) -> float:
        """Score concessions requested (0-100, higher = less concessions)."""
        total_concessions = (
            offer.seller_closing_cost_credit +
            offer.repair_credit +
            offer.other_concessions
        )

        # As percentage of purchase price
        concession_percent = (total_concessions / offer.purchase_price * 100) if offer.purchase_price > 0 else 0

        if concession_percent == 0:
            score = 100
        elif concession_percent <= 1:
            score = 90
        elif concession_percent <= 2:
            score = 80
        elif concession_percent <= 3:
            score = 70
        elif concession_percent <= 5:
            score = 60
        else:
            score = max(0, 60 - ((concession_percent - 5) * 10))

        return score

    def _score_to_grade(self, score: float) -> str:
        """Convert numerical score to letter grade."""
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"

    def _generate_recommendation(self, score: float, offer: Offer) -> str:
        """Generate recommendation based on score."""
        if score >= 85:
            return "Strong offer - Recommend acceptance or minimal counter"
        elif score >= 75:
            return "Good offer - Consider acceptance or strategic counter"
        elif score >= 65:
            return "Fair offer - Counter to improve terms"
        elif score >= 55:
            return "Weak offer - Aggressive counter or rejection advised"
        else:
            return "Poor offer - Recommend rejection unless no other options"

    def compare_offers(
        self,
        offers: List[Offer],
        seller_timeline_days: int = 45
    ) -> List[Dict[str, any]]:
        """
        Compare multiple offers and rank them.

        Args:
            offers: List of Offer objects
            seller_timeline_days: Seller's preferred timeline

        Returns:
            Sorted list of offer analyses
        """
        comparisons = []

        for offer in offers:
            net_proceeds = self.calculate_net_proceeds(offer)
            score_data = self.score_offer(offer, seller_timeline_days)

            comparisons.append({
                'offer_id': offer.offer_id,
                'purchase_price': offer.purchase_price,
                'net_proceeds': net_proceeds['net_proceeds'],
                'total_score': score_data['total_score'],
                'grade': score_data['grade'],
                'loan_type': offer.loan_type.value,
                'down_payment_percent': offer.down_payment_percent * 100,
                'closing_days': offer.closing_days,
                'total_concessions': net_proceeds['seller_concessions'],
                'recommendation': score_data['recommendation'],
                'component_scores': score_data['component_scores']
            })

        # Sort by total score (highest first)
        comparisons.sort(key=lambda x: x['total_score'], reverse=True)

        return comparisons

    def generate_counteroffer_strategy(
        self,
        offer: Offer,
        seller_bottom_line: float,
        seller_max_timeline: int
    ) -> Dict[str, any]:
        """
        Generate strategic counteroffer recommendations.

        Args:
            offer: Original offer to counter
            seller_bottom_line: Minimum acceptable price
            seller_max_timeline: Maximum acceptable closing days

        Returns:
            Counteroffer strategy with specific recommendations
        """
        # Calculate gap from list price
        price_gap = self.list_price - offer.purchase_price
        price_gap_percent = (price_gap / self.list_price * 100) if self.list_price > 0 else 0

        # Determine if offer is above seller's bottom line
        above_bottom_line = offer.purchase_price >= seller_bottom_line

        strategy = {
            'should_counter': True,
            'counter_price': 0,
            'concession_counter': 0,
            'timeline_counter': 0,
            'rationale': [],
            'negotiation_leverage': '',
            'talking_points': []
        }

        # Price counter strategy
        if price_gap_percent > 10:
            # Large gap - counter closer to list
            strategy['counter_price'] = self.list_price - (price_gap * 0.3)
            strategy['rationale'].append("Large price gap - counter aggressively")
        elif price_gap_percent > 5:
            # Moderate gap - split the difference
            strategy['counter_price'] = self.list_price - (price_gap * 0.5)
            strategy['rationale'].append("Moderate gap - counter at midpoint")
        elif price_gap_percent > 2:
            # Small gap - minor counter
            strategy['counter_price'] = self.list_price - (price_gap * 0.7)
            strategy['rationale'].append("Small gap - minimal counter")
        else:
            # Very close to ask
            strategy['counter_price'] = offer.purchase_price
            strategy['rationale'].append("Price is acceptable")

        # If counter price is below bottom line, adjust
        if strategy['counter_price'] < seller_bottom_line:
            strategy['counter_price'] = seller_bottom_line
            strategy['rationale'].append("Adjusted to seller's minimum acceptable price")

        # Concession counter
        total_concessions = (
            offer.seller_closing_cost_credit +
            offer.repair_credit +
            offer.other_concessions
        )

        if total_concessions > offer.purchase_price * 0.03:
            # High concessions - counter to reduce
            strategy['concession_counter'] = offer.purchase_price * 0.02
            strategy['rationale'].append("Reduce excessive seller concessions")
        else:
            strategy['concession_counter'] = total_concessions

        # Timeline counter
        if offer.closing_days > seller_max_timeline:
            strategy['timeline_counter'] = seller_max_timeline
            strategy['rationale'].append(f"Buyer timeline too long - counter to {seller_max_timeline} days")
        else:
            strategy['timeline_counter'] = offer.closing_days

        # Determine leverage
        if self.days_on_market < 14:
            strategy['negotiation_leverage'] = "Strong (fresh listing, high interest)"
        elif self.days_on_market < 30:
            strategy['negotiation_leverage'] = "Moderate (normal market time)"
        else:
            strategy['negotiation_leverage'] = "Weak (property sitting, may need to be flexible)"

        # Generate talking points
        strategy['talking_points'] = [
            f"Property is priced competitively at ${self.list_price:,.0f} based on recent comps",
            f"We've received strong interest (adjust based on actual interest)",
            f"Seller is motivated but expects fair market value",
            f"Willing to work with qualified buyers on timeline"
        ]

        # Overall recommendation
        if above_bottom_line and total_concessions < offer.purchase_price * 0.03:
            strategy['should_counter'] = False
            strategy['rationale'].append("Offer meets minimum criteria - recommend acceptance")

        return strategy

    def assess_multiple_offer_situation(
        self,
        offers: List[Offer],
        seller_timeline_days: int = 45
    ) -> Dict[str, any]:
        """
        Provide strategy for multiple offer situations.

        Args:
            offers: List of competing offers
            seller_timeline_days: Seller's timeline preference

        Returns:
            Multiple offer strategy and recommendations
        """
        num_offers = len(offers)

        # Compare all offers
        comparisons = self.compare_offers(offers, seller_timeline_days)

        # Get top offer
        top_offer = comparisons[0]

        # Determine strategy
        if num_offers >= 5:
            strategy_type = "Highest and Best"
            recommendation = (
                "Send highest and best request to all buyers. Set 24-48 hour deadline. "
                "Request best price, terms, and proof of financial capability."
            )
        elif num_offers >= 3:
            strategy_type = "Competitive Situation"
            recommendation = (
                "Counter top 2-3 offers. Request improved terms. "
                "Create urgency with short counter expiration."
            )
        else:
            strategy_type = "Standard Negotiation"
            recommendation = (
                "Counter strongest offer. Keep backup offer(s) warm. "
                "Negotiate directly with preferred buyer."
            )

        return {
            'num_offers': num_offers,
            'strategy_type': strategy_type,
            'recommendation': recommendation,
            'top_offer_id': top_offer['offer_id'],
            'top_offer_score': top_offer['total_score'],
            'top_offer_net': top_offer['net_proceeds'],
            'offer_rankings': comparisons,
            'highest_and_best_template': self._generate_highest_best_template() if num_offers >= 5 else None
        }

    def _generate_highest_best_template(self) -> str:
        """Generate template for highest and best request."""
        return """
HIGHEST AND BEST REQUEST

Thank you for your offer on [Property Address]. We have received multiple offers
and are requesting highest and best terms from all interested buyers.

Please submit your best and final offer by [DEADLINE - 24-48 hours from now] including:

1. Best purchase price
2. Proof of funds or updated pre-approval letter
3. Proposed closing timeline
4. Any seller concessions requested
5. Contingency periods

Offers received after the deadline may not be considered. All offers will be
reviewed and seller will make a decision within 24 hours of deadline.

We appreciate your interest and look forward to reviewing your best terms.
"""


def main():
    """Example usage of the OfferAnalyzer."""

    # Example: Property listed at $485K, on market 12 days
    analyzer = OfferAnalyzer(
        list_price=485000,
        days_on_market=12,
        seller_closing_costs_percent=0.06
    )

    # Offer 1: Strong cash offer
    offer1 = Offer(
        offer_id="Offer A - Cash",
        purchase_price=475000,
        earnest_money=10000,
        down_payment_percent=1.0,  # Cash
        loan_type=LoanType.CASH,
        inspection_period_days=7,
        appraisal_contingency=False,
        financing_contingency=False,
        home_sale_contingency=False,
        closing_days=14,
        offer_expiration_hours=24,
        seller_closing_cost_credit=0,
        repair_credit=0,
        other_concessions=0,
        pre_approval_quality="strong",
        proof_of_funds=True,
        lender_reputation="excellent",
        as_is_clause=True
    )

    # Offer 2: Higher price but financed
    offer2 = Offer(
        offer_id="Offer B - Conventional",
        purchase_price=490000,
        earnest_money=5000,
        down_payment_percent=0.20,
        loan_type=LoanType.CONVENTIONAL,
        inspection_period_days=10,
        appraisal_contingency=True,
        financing_contingency=True,
        home_sale_contingency=False,
        closing_days=45,
        offer_expiration_hours=48,
        seller_closing_cost_credit=5000,
        repair_credit=0,
        other_concessions=0,
        pre_approval_quality="strong",
        proof_of_funds=False,
        lender_reputation="good",
        as_is_clause=False
    )

    print("=== OFFER ANALYSIS ===\n")
    print(f"List Price: ${analyzer.list_price:,.0f}")
    print(f"Days on Market: {analyzer.days_on_market}\n")

    # Compare offers
    print("=== COMPARING TWO OFFERS ===\n")
    comparison = analyzer.compare_offers([offer1, offer2], seller_timeline_days=30)

    for i, comp in enumerate(comparison, 1):
        print(f"\n{i}. {comp['offer_id']}")
        print(f"   Purchase Price: ${comp['purchase_price']:,.0f}")
        print(f"   Net Proceeds: ${comp['net_proceeds']:,.0f}")
        print(f"   Total Score: {comp['total_score']}/100 (Grade: {comp['grade']})")
        print(f"   Loan Type: {comp['loan_type']}")
        print(f"   Down Payment: {comp['down_payment_percent']:.0f}%")
        print(f"   Closing: {comp['closing_days']} days")
        print(f"   Concessions: ${comp['total_concessions']:,.0f}")
        print(f"   Recommendation: {comp['recommendation']}")

    # Detailed analysis of top offer
    print("\n\n=== DETAILED ANALYSIS OF TOP OFFER ===")
    top_offer = offer1 if comparison[0]['offer_id'] == "Offer A - Cash" else offer2

    net_proceeds = analyzer.calculate_net_proceeds(top_offer)
    print(f"\nNET PROCEEDS CALCULATION:")
    print(f"  Gross Sale Price: ${net_proceeds['gross_sale_price']:,.0f}")
    print(f"  Commission (6%): -${net_proceeds['commission']:,.0f}")
    print(f"  Seller Concessions: -${net_proceeds['seller_concessions']:,.0f}")
    print(f"  Other Closing Costs: -${net_proceeds['other_closing_costs']:,.0f}")
    print(f"  NET TO SELLER: ${net_proceeds['net_proceeds']:,.0f}")
    print(f"  ({net_proceeds['net_as_percent_of_list']:.1f}% of list price)")

    scores = analyzer.score_offer(top_offer, seller_timeline_days=30)
    print(f"\nCOMPONENT SCORES:")
    for component, score in scores['component_scores'].items():
        print(f"  {component}: {score}/100")


if __name__ == "__main__":
    main()
