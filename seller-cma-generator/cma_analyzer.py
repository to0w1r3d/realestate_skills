"""
Comparative Market Analysis (CMA) Analyzer

Generates professional CMA reports with price per square foot analysis,
comparable adjustments, pricing recommendations, and market positioning insights.
"""

from typing import List, Dict, Tuple
from dataclasses import dataclass
from datetime import datetime, timedelta
import statistics


@dataclass
class Property:
    """Represents a property with key characteristics."""
    address: str
    bedrooms: int
    bathrooms: float
    square_feet: int
    lot_size: float  # in acres
    year_built: int
    sale_price: float = 0  # 0 for active listings
    sale_date: str = ""
    days_on_market: int = 0
    condition: str = "average"  # excellent, good, average, fair, poor
    upgrades: List[str] = None

    def __post_init__(self):
        if self.upgrades is None:
            self.upgrades = []


class CMAAnalyzer:
    """Analyzes comparable properties and generates pricing recommendations."""

    # Standard adjustment values (per square foot or fixed amounts)
    ADJUSTMENT_VALUES = {
        'bedroom': 10000,  # Per bedroom difference
        'bathroom': 5000,   # Per bathroom difference
        'sqft': 50,        # Per square foot difference
        'lot_size': 20000, # Per acre difference
        'age': 2000,       # Per 10-year age difference
        'condition_multiplier': {
            'excellent': 1.10,
            'good': 1.03,
            'average': 1.00,
            'fair': 0.95,
            'poor': 0.85
        },
        'garage': 15000,
        'pool': 25000,
        'updated_kitchen': 20000,
        'updated_bathrooms': 15000,
        'new_roof': 12000,
        'new_hvac': 8000,
        'hardwood_floors': 10000,
        'fireplace': 5000
    }

    def __init__(self, subject_property: Property):
        """
        Initialize CMA analyzer with subject property.

        Args:
            subject_property: The property being analyzed for sale
        """
        self.subject = subject_property

    def calculate_price_per_sqft(self, properties: List[Property]) -> Dict[str, float]:
        """
        Calculate price per square foot statistics from comparable sales.

        Args:
            properties: List of sold comparable properties

        Returns:
            Dictionary with price per sqft statistics
        """
        price_per_sqft = [
            prop.sale_price / prop.square_feet
            for prop in properties
            if prop.sale_price > 0
        ]

        if not price_per_sqft:
            return {}

        return {
            'low': round(min(price_per_sqft), 2),
            'high': round(max(price_per_sqft), 2),
            'average': round(statistics.mean(price_per_sqft), 2),
            'median': round(statistics.median(price_per_sqft), 2),
            'sample_size': len(price_per_sqft)
        }

    def adjust_comparable(
        self,
        comparable: Property,
        detailed: bool = True
    ) -> Dict[str, any]:
        """
        Calculate adjusted value of comparable relative to subject property.

        Args:
            comparable: Comparable property to adjust
            detailed: Whether to return detailed adjustment breakdown

        Returns:
            Dictionary with adjusted value and breakdown
        """
        adjustments = {}
        total_adjustment = 0

        # Bedroom adjustment
        bed_diff = self.subject.bedrooms - comparable.bedrooms
        if bed_diff != 0:
            bed_adjustment = bed_diff * self.ADJUSTMENT_VALUES['bedroom']
            adjustments['bedrooms'] = bed_adjustment
            total_adjustment += bed_adjustment

        # Bathroom adjustment
        bath_diff = self.subject.bathrooms - comparable.bathrooms
        if bath_diff != 0:
            bath_adjustment = bath_diff * self.ADJUSTMENT_VALUES['bathroom']
            adjustments['bathrooms'] = bath_adjustment
            total_adjustment += bath_adjustment

        # Square footage adjustment
        sqft_diff = self.subject.square_feet - comparable.square_feet
        if abs(sqft_diff) > 50:  # Only adjust if difference > 50 sqft
            sqft_adjustment = sqft_diff * self.ADJUSTMENT_VALUES['sqft']
            adjustments['square_feet'] = sqft_adjustment
            total_adjustment += sqft_adjustment

        # Lot size adjustment
        lot_diff = self.subject.lot_size - comparable.lot_size
        if abs(lot_diff) > 0.1:  # Only adjust if difference > 0.1 acres
            lot_adjustment = lot_diff * self.ADJUSTMENT_VALUES['lot_size']
            adjustments['lot_size'] = lot_adjustment
            total_adjustment += lot_adjustment

        # Age adjustment (per decade)
        age_diff = (self.subject.year_built - comparable.year_built) / 10
        if abs(age_diff) >= 1:
            age_adjustment = age_diff * self.ADJUSTMENT_VALUES['age']
            adjustments['age'] = age_adjustment
            total_adjustment += age_adjustment

        # Condition adjustment (percentage-based)
        subject_multiplier = self.ADJUSTMENT_VALUES['condition_multiplier'].get(
            self.subject.condition, 1.0
        )
        comp_multiplier = self.ADJUSTMENT_VALUES['condition_multiplier'].get(
            comparable.condition, 1.0
        )
        condition_adjustment = comparable.sale_price * (subject_multiplier - comp_multiplier)
        if abs(condition_adjustment) > 100:
            adjustments['condition'] = condition_adjustment
            total_adjustment += condition_adjustment

        # Feature adjustments (based on upgrades)
        subject_features = set(self.subject.upgrades)
        comp_features = set(comparable.upgrades)

        # Features subject has that comp doesn't
        for feature in subject_features - comp_features:
            if feature in self.ADJUSTMENT_VALUES:
                feature_value = self.ADJUSTMENT_VALUES[feature]
                adjustments[f'add_{feature}'] = feature_value
                total_adjustment += feature_value

        # Features comp has that subject doesn't
        for feature in comp_features - subject_features:
            if feature in self.ADJUSTMENT_VALUES:
                feature_value = -self.ADJUSTMENT_VALUES[feature]
                adjustments[f'remove_{feature}'] = feature_value
                total_adjustment += feature_value

        adjusted_value = comparable.sale_price + total_adjustment

        result = {
            'comparable_address': comparable.address,
            'sale_price': round(comparable.sale_price, 2),
            'total_adjustment': round(total_adjustment, 2),
            'adjusted_value': round(adjusted_value, 2),
            'price_per_sqft': round(comparable.sale_price / comparable.square_feet, 2),
            'adjusted_price_per_sqft': round(adjusted_value / self.subject.square_feet, 2)
        }

        if detailed:
            result['adjustment_breakdown'] = {
                k: round(v, 2) for k, v in adjustments.items()
            }

        return result

    def generate_cma_report(
        self,
        sold_comps: List[Property],
        active_comps: List[Property] = None
    ) -> Dict[str, any]:
        """
        Generate comprehensive CMA report with pricing recommendations.

        Args:
            sold_comps: List of recently sold comparable properties
            active_comps: List of currently active comparable listings

        Returns:
            Dictionary with complete CMA analysis
        """
        if active_comps is None:
            active_comps = []

        # Calculate price per sqft from sold comps
        price_per_sqft_stats = self.calculate_price_per_sqft(sold_comps)

        # Adjust all sold comparables
        adjusted_comps = [
            self.adjust_comparable(comp, detailed=True)
            for comp in sold_comps
        ]

        # Calculate adjusted value range
        adjusted_values = [comp['adjusted_value'] for comp in adjusted_comps]

        value_range = {
            'low': round(min(adjusted_values), 2) if adjusted_values else 0,
            'high': round(max(adjusted_values), 2) if adjusted_values else 0,
            'average': round(statistics.mean(adjusted_values), 2) if adjusted_values else 0,
            'median': round(statistics.median(adjusted_values), 2) if adjusted_values else 0
        }

        # Analyze active competition
        active_analysis = self._analyze_active_competition(active_comps)

        # Generate pricing recommendations
        pricing_recommendations = self._generate_pricing_strategy(
            value_range,
            active_analysis,
            sold_comps
        )

        return {
            'subject_property': {
                'address': self.subject.address,
                'bedrooms': self.subject.bedrooms,
                'bathrooms': self.subject.bathrooms,
                'square_feet': self.subject.square_feet,
                'condition': self.subject.condition
            },
            'price_per_sqft_analysis': price_per_sqft_stats,
            'adjusted_comparables': adjusted_comps,
            'value_range': value_range,
            'active_competition': active_analysis,
            'pricing_recommendations': pricing_recommendations,
            'market_summary': self._generate_market_summary(sold_comps, active_comps)
        }

    def _analyze_active_competition(
        self,
        active_comps: List[Property]
    ) -> Dict[str, any]:
        """Analyze currently active competing listings."""
        if not active_comps:
            return {'message': 'No active competition data provided'}

        list_prices = [comp.sale_price for comp in active_comps if comp.sale_price > 0]
        dom_values = [comp.days_on_market for comp in active_comps]

        competition_details = []
        for comp in active_comps:
            competition_details.append({
                'address': comp.address,
                'list_price': round(comp.sale_price, 2),
                'price_per_sqft': round(comp.sale_price / comp.square_feet, 2),
                'days_on_market': comp.days_on_market,
                'bedrooms': comp.bedrooms,
                'bathrooms': comp.bathrooms,
                'square_feet': comp.square_feet
            })

        return {
            'total_active_listings': len(active_comps),
            'price_range': {
                'low': round(min(list_prices), 2) if list_prices else 0,
                'high': round(max(list_prices), 2) if list_prices else 0,
                'average': round(statistics.mean(list_prices), 2) if list_prices else 0
            },
            'average_dom': round(statistics.mean(dom_values), 1) if dom_values else 0,
            'competition_details': competition_details
        }

    def _generate_pricing_strategy(
        self,
        value_range: Dict[str, float],
        active_analysis: Dict[str, any],
        sold_comps: List[Property]
    ) -> Dict[str, any]:
        """Generate pricing recommendations with different strategies."""
        median_value = value_range['median']
        average_value = value_range['average']

        # Calculate average DOM from sold comps
        avg_dom = statistics.mean([
            comp.days_on_market for comp in sold_comps
            if comp.days_on_market > 0
        ]) if sold_comps else 30

        strategies = {
            'aggressive': {
                'price': round(median_value * 0.97, 2),
                'description': 'Price below market to generate multiple offers',
                'estimated_dom': round(avg_dom * 0.5, 0),
                'probability_of_sale': '90-95%',
                'target_scenario': 'Quick sale needed, multiple offer situation desired'
            },
            'moderate': {
                'price': round(median_value, 2),
                'description': 'Price at true market value',
                'estimated_dom': round(avg_dom, 0),
                'probability_of_sale': '75-85%',
                'target_scenario': 'Standard timeline, balanced approach'
            },
            'conservative': {
                'price': round(median_value * 1.03, 2),
                'description': 'Price above market to test ceiling',
                'estimated_dom': round(avg_dom * 1.5, 0),
                'probability_of_sale': '50-65%',
                'target_scenario': 'Flexible timeline, unique property features'
            },
            'premium': {
                'price': round(value_range['high'], 2),
                'description': 'Price at top of range for exceptional property',
                'estimated_dom': round(avg_dom * 2, 0),
                'probability_of_sale': '30-45%',
                'target_scenario': 'Luxury features, no urgency, testing market'
            }
        }

        return {
            'recommended_strategy': 'moderate',  # Default recommendation
            'strategies': strategies,
            'notes': [
                'Aggressive pricing works best in balanced or buyer\'s markets',
                'Conservative pricing requires excellent condition and marketing',
                'Monitor DOM closely - adjust pricing if no showings within 2 weeks',
                'Consider market velocity when choosing strategy'
            ]
        }

    def _generate_market_summary(
        self,
        sold_comps: List[Property],
        active_comps: List[Property]
    ) -> Dict[str, str]:
        """Generate market condition summary."""
        num_sold = len(sold_comps)
        num_active = len(active_comps)

        # Calculate absorption rate (months of inventory)
        # Sold per month = num_sold / 6 (assuming 6-month data)
        sales_per_month = num_sold / 6 if num_sold > 0 else 0
        months_of_inventory = (
            num_active / sales_per_month if sales_per_month > 0 else 0
        )

        # Determine market type
        if months_of_inventory < 3:
            market_type = "Strong Seller's Market"
        elif months_of_inventory < 6:
            market_type = "Balanced Market"
        else:
            market_type = "Buyer's Market"

        # Average DOM from sold comps
        avg_dom = statistics.mean([
            comp.days_on_market for comp in sold_comps
            if comp.days_on_market > 0
        ]) if sold_comps else 0

        return {
            'market_type': market_type,
            'months_of_inventory': round(months_of_inventory, 1),
            'average_days_on_market': round(avg_dom, 0),
            'total_sold_6_months': num_sold,
            'current_active_listings': num_active,
            'recommendation': self._get_market_recommendation(market_type, avg_dom)
        }

    def _get_market_recommendation(
        self,
        market_type: str,
        avg_dom: float
    ) -> str:
        """Get market-specific recommendation."""
        if market_type == "Strong Seller's Market":
            return "Price competitively to attract multiple offers. Prepare for quick negotiations."
        elif market_type == "Balanced Market":
            return "Price at market value. Focus on presentation and marketing to stand out."
        else:
            return "Price aggressively. Invest in staging and marketing. Be prepared to negotiate."


def main():
    """Example usage of the CMAAnalyzer."""

    # Subject property (the one being listed)
    subject = Property(
        address="456 Maple Avenue",
        bedrooms=4,
        bathrooms=2.0,
        square_feet=2200,
        lot_size=0.25,
        year_built=1995,
        condition="good",
        upgrades=["updated_kitchen", "updated_bathrooms", "new_roof"]
    )

    # Sold comparables
    sold_comps = [
        Property(
            address="123 Oak Street",
            bedrooms=4,
            bathrooms=2.0,
            square_feet=2150,
            lot_size=0.22,
            year_built=1998,
            sale_price=485000,
            sale_date="2024-09-15",
            days_on_market=45,
            condition="average",
            upgrades=["updated_kitchen"]
        ),
        Property(
            address="789 Pine Drive",
            bedrooms=4,
            bathrooms=2.5,
            square_feet=2300,
            lot_size=0.28,
            year_built=1992,
            sale_price=510000,
            sale_date="2024-10-01",
            days_on_market=18,
            condition="good",
            upgrades=["updated_kitchen", "updated_bathrooms", "hardwood_floors"]
        ),
        Property(
            address="321 Elm Court",
            bedrooms=3,
            bathrooms=2.0,
            square_feet=2100,
            lot_size=0.25,
            year_built=1997,
            sale_price=465000,
            sale_date="2024-08-20",
            days_on_market=62,
            condition="fair",
            upgrades=[]
        )
    ]

    # Active competition
    active_comps = [
        Property(
            address="555 Birch Lane",
            bedrooms=4,
            bathrooms=2.0,
            square_feet=2250,
            lot_size=0.30,
            year_built=1994,
            sale_price=499000,  # List price
            days_on_market=25,
            condition="average"
        ),
        Property(
            address="888 Cedar Way",
            bedrooms=4,
            bathrooms=2.5,
            square_feet=2400,
            lot_size=0.28,
            year_built=1990,
            sale_price=525000,  # List price
            days_on_market=8,
            condition="excellent"
        )
    ]

    # Generate CMA
    analyzer = CMAAnalyzer(subject)
    cma_report = analyzer.generate_cma_report(sold_comps, active_comps)

    # Display results
    print("=== COMPARATIVE MARKET ANALYSIS ===")
    print(f"\nSubject Property: {subject.address}")
    print(f"{subject.bedrooms}bd / {subject.bathrooms}ba | {subject.square_feet:,} sqft | {subject.condition}")

    print("\n=== PRICE PER SQFT ANALYSIS ===")
    ppsf = cma_report['price_per_sqft_analysis']
    print(f"Range: ${ppsf['low']} - ${ppsf['high']}")
    print(f"Average: ${ppsf['average']} | Median: ${ppsf['median']}")

    print("\n=== ADJUSTED COMPARABLE VALUES ===")
    for comp in cma_report['adjusted_comparables']:
        print(f"\n{comp['comparable_address']}")
        print(f"  Sale Price: ${comp['sale_price']:,.0f}")
        print(f"  Total Adjustment: ${comp['total_adjustment']:,.0f}")
        print(f"  Adjusted Value: ${comp['adjusted_value']:,.0f}")

    print("\n=== VALUE RANGE ===")
    vr = cma_report['value_range']
    print(f"Low: ${vr['low']:,.0f}")
    print(f"High: ${vr['high']:,.0f}")
    print(f"Average: ${vr['average']:,.0f}")
    print(f"Median: ${vr['median']:,.0f}")

    print("\n=== PRICING RECOMMENDATIONS ===")
    for strategy_name, strategy in cma_report['pricing_recommendations']['strategies'].items():
        print(f"\n{strategy_name.upper()}: ${strategy['price']:,.0f}")
        print(f"  {strategy['description']}")
        print(f"  Estimated DOM: {strategy['estimated_dom']} days")
        print(f"  Probability: {strategy['probability_of_sale']}")

    print("\n=== MARKET SUMMARY ===")
    ms = cma_report['market_summary']
    print(f"Market Type: {ms['market_type']}")
    print(f"Months of Inventory: {ms['months_of_inventory']}")
    print(f"Average DOM: {ms['average_days_on_market']} days")
    print(f"Recommendation: {ms['recommendation']}")


if __name__ == "__main__":
    main()
