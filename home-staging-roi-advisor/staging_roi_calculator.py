"""
Home Staging and Improvement ROI Calculator

Calculates return on investment for home improvements, staging decisions,
and pre-listing preparations. Helps prioritize improvements by ROI and impact.
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum


class ImprovementCategory(Enum):
    """Categories of home improvements."""
    CRITICAL_REPAIR = "critical_repair"
    KITCHEN = "kitchen"
    BATHROOM = "bathroom"
    FLOORING = "flooring"
    PAINT = "paint"
    CURB_APPEAL = "curb_appeal"
    STAGING = "staging"
    COSMETIC = "cosmetic"
    MECHANICAL = "mechanical"


@dataclass
class Improvement:
    """Represents a single home improvement or repair."""
    name: str
    category: ImprovementCategory
    estimated_cost: float
    estimated_value_increase: float
    impact_score: int  # 1-10 scale for buyer appeal impact
    time_to_complete_days: int
    priority_level: str = "optional"  # critical, high, medium, low, optional


class StagingROICalculator:
    """Calculates ROI for home improvements and staging investments."""

    # Typical ROI ranges for common improvements (national averages)
    IMPROVEMENT_ROI_RANGES = {
        ImprovementCategory.CRITICAL_REPAIR: (0.80, 1.20),  # 80-120% ROI
        ImprovementCategory.KITCHEN: (0.50, 0.85),  # Minor update to full remodel
        ImprovementCategory.BATHROOM: (0.60, 0.90),
        ImprovementCategory.FLOORING: (0.60, 0.90),
        ImprovementCategory.PAINT: (2.00, 4.00),  # Highest ROI
        ImprovementCategory.CURB_APPEAL: (1.00, 2.00),
        ImprovementCategory.STAGING: (1.00, 3.00),  # Professional staging
        ImprovementCategory.COSMETIC: (0.70, 1.50),
        ImprovementCategory.MECHANICAL: (0.50, 0.80),  # HVAC, plumbing
    }

    # Typical cost ranges for common improvements
    TYPICAL_COSTS = {
        'minor_kitchen_update': (3000, 8000),
        'major_kitchen_remodel': (20000, 50000),
        'bathroom_update': (5000, 12000),
        'full_bathroom_remodel': (15000, 30000),
        'interior_paint_whole_house': (2000, 5000),
        'hardwood_floor_refinish': (3000, 8000),
        'new_carpet_whole_house': (2500, 6000),
        'landscaping_curb_appeal': (2000, 8000),
        'professional_staging_3month': (3000, 8000),
        'roof_replacement': (8000, 20000),
        'hvac_replacement': (5000, 12000),
        'window_replacement': (8000, 15000),
    }

    def __init__(self, current_home_value: float, market_type: str = "balanced"):
        """
        Initialize ROI calculator.

        Args:
            current_home_value: Current estimated value of home as-is
            market_type: "sellers", "balanced", or "buyers" market
        """
        self.current_value = current_home_value
        self.market_type = market_type

        # Market multipliers affect ROI expectations
        self.market_multipliers = {
            "sellers": 1.2,  # Higher ROI in seller's market
            "balanced": 1.0,
            "buyers": 0.8,   # Lower ROI in buyer's market
        }

    def calculate_improvement_roi(self, improvement: Improvement) -> Dict[str, float]:
        """
        Calculate detailed ROI for a specific improvement.

        Args:
            improvement: Improvement object with cost and value estimates

        Returns:
            Dictionary with ROI metrics
        """
        # Base ROI calculation
        roi_ratio = (
            improvement.estimated_value_increase / improvement.estimated_cost
            if improvement.estimated_cost > 0 else 0
        )
        roi_percentage = roi_ratio * 100

        # Net profit/loss
        net_gain = improvement.estimated_value_increase - improvement.estimated_cost

        # Adjusted for market conditions
        market_multiplier = self.market_multipliers.get(self.market_type, 1.0)
        adjusted_value_increase = improvement.estimated_value_increase * market_multiplier
        adjusted_roi = (adjusted_value_increase / improvement.estimated_cost * 100
                       if improvement.estimated_cost > 0 else 0)

        # Calculate impact-to-cost ratio (efficiency metric)
        impact_to_cost = (
            improvement.impact_score / (improvement.estimated_cost / 1000)
            if improvement.estimated_cost > 0 else 0
        )

        return {
            'improvement_name': improvement.name,
            'category': improvement.category.value,
            'cost': round(improvement.estimated_cost, 2),
            'estimated_value_increase': round(improvement.estimated_value_increase, 2),
            'roi_ratio': round(roi_ratio, 2),
            'roi_percentage': round(roi_percentage, 2),
            'net_gain': round(net_gain, 2),
            'adjusted_roi_percentage': round(adjusted_roi, 2),
            'impact_score': improvement.impact_score,
            'impact_to_cost_ratio': round(impact_to_cost, 2),
            'time_to_complete': improvement.time_to_complete_days,
            'priority': improvement.priority_level
        }

    def prioritize_improvements(
        self,
        improvements: List[Improvement],
        sort_by: str = "roi"
    ) -> List[Dict[str, any]]:
        """
        Prioritize improvements based on selected criteria.

        Args:
            improvements: List of Improvement objects to evaluate
            sort_by: "roi", "impact", "cost", or "efficiency"

        Returns:
            Sorted list of improvement analyses
        """
        analyses = [self.calculate_improvement_roi(imp) for imp in improvements]

        # Sort based on criteria
        if sort_by == "roi":
            analyses.sort(key=lambda x: x['roi_percentage'], reverse=True)
        elif sort_by == "impact":
            analyses.sort(key=lambda x: x['impact_score'], reverse=True)
        elif sort_by == "cost":
            analyses.sort(key=lambda x: x['cost'])
        elif sort_by == "efficiency":
            analyses.sort(key=lambda x: x['impact_to_cost_ratio'], reverse=True)

        return analyses

    def optimize_budget_allocation(
        self,
        improvements: List[Improvement],
        total_budget: float
    ) -> Dict[str, any]:
        """
        Optimize budget allocation across improvements for maximum ROI.

        Args:
            improvements: List of potential improvements
            total_budget: Total available budget

        Returns:
            Dictionary with recommended allocation
        """
        # Separate critical repairs from optional improvements
        critical = [imp for imp in improvements
                   if imp.priority_level == "critical"]
        high_priority = [imp for imp in improvements
                        if imp.priority_level == "high"]
        optional = [imp for imp in improvements
                   if imp.priority_level in ["medium", "low", "optional"]]

        allocated_budget = 0
        recommended_improvements = []
        budget_remaining = total_budget

        # First, allocate to critical repairs
        for imp in sorted(critical, key=lambda x: x.estimated_cost):
            if allocated_budget + imp.estimated_cost <= total_budget:
                recommended_improvements.append(imp)
                allocated_budget += imp.estimated_cost
                budget_remaining -= imp.estimated_cost

        # Then, allocate to high-priority items by ROI
        high_priority_with_roi = [
            (imp, self.calculate_improvement_roi(imp))
            for imp in high_priority
        ]
        high_priority_with_roi.sort(
            key=lambda x: x[1]['roi_percentage'],
            reverse=True
        )

        for imp, roi_data in high_priority_with_roi:
            if allocated_budget + imp.estimated_cost <= total_budget:
                recommended_improvements.append(imp)
                allocated_budget += imp.estimated_cost
                budget_remaining -= imp.estimated_cost

        # Finally, allocate remaining budget to optional by efficiency
        optional_with_efficiency = [
            (imp, self.calculate_improvement_roi(imp))
            for imp in optional
        ]
        optional_with_efficiency.sort(
            key=lambda x: x[1]['impact_to_cost_ratio'],
            reverse=True
        )

        for imp, roi_data in optional_with_efficiency:
            if allocated_budget + imp.estimated_cost <= total_budget:
                recommended_improvements.append(imp)
                allocated_budget += imp.estimated_cost
                budget_remaining -= imp.estimated_cost

        # Calculate total expected value increase
        total_value_increase = sum(
            imp.estimated_value_increase for imp in recommended_improvements
        )

        # Calculate overall ROI
        overall_roi = (
            (total_value_increase / allocated_budget * 100)
            if allocated_budget > 0 else 0
        )

        return {
            'total_budget': round(total_budget, 2),
            'allocated_budget': round(allocated_budget, 2),
            'budget_remaining': round(budget_remaining, 2),
            'recommended_improvements': [
                {
                    'name': imp.name,
                    'cost': imp.estimated_cost,
                    'value_increase': imp.estimated_value_increase,
                    'priority': imp.priority_level,
                    'category': imp.category.value
                }
                for imp in recommended_improvements
            ],
            'total_value_increase': round(total_value_increase, 2),
            'overall_roi_percentage': round(overall_roi, 2),
            'number_of_improvements': len(recommended_improvements)
        }

    def compare_strategies(
        self,
        strategy_a: List[Improvement],
        strategy_b: List[Improvement]
    ) -> Dict[str, any]:
        """
        Compare two different improvement strategies.

        Args:
            strategy_a: First improvement strategy
            strategy_b: Second improvement strategy

        Returns:
            Comparison of both strategies
        """
        def analyze_strategy(improvements: List[Improvement]) -> Dict:
            total_cost = sum(imp.estimated_cost for imp in improvements)
            total_value = sum(imp.estimated_value_increase for imp in improvements)
            avg_impact = sum(imp.impact_score for imp in improvements) / len(improvements) if improvements else 0
            total_time = max([imp.time_to_complete_days for imp in improvements]) if improvements else 0
            roi = (total_value / total_cost * 100) if total_cost > 0 else 0

            return {
                'total_cost': round(total_cost, 2),
                'total_value_increase': round(total_value, 2),
                'roi_percentage': round(roi, 2),
                'net_gain': round(total_value - total_cost, 2),
                'average_impact_score': round(avg_impact, 2),
                'estimated_timeline_days': total_time,
                'number_of_improvements': len(improvements)
            }

        strategy_a_results = analyze_strategy(strategy_a)
        strategy_b_results = analyze_strategy(strategy_b)

        # Determine which is better
        if strategy_a_results['roi_percentage'] > strategy_b_results['roi_percentage']:
            recommendation = "Strategy A has higher ROI"
        elif strategy_b_results['roi_percentage'] > strategy_a_results['roi_percentage']:
            recommendation = "Strategy B has higher ROI"
        else:
            recommendation = "Both strategies have equal ROI"

        return {
            'strategy_a': strategy_a_results,
            'strategy_b': strategy_b_results,
            'recommendation': recommendation,
            'roi_difference': round(
                strategy_a_results['roi_percentage'] - strategy_b_results['roi_percentage'],
                2
            ),
            'cost_difference': round(
                strategy_a_results['total_cost'] - strategy_b_results['total_cost'],
                2
            ),
            'value_difference': round(
                strategy_a_results['total_value_increase'] - strategy_b_results['total_value_increase'],
                2
            )
        }

    def generate_staging_recommendations(
        self,
        home_type: str,
        price_range: str,
        condition: str
    ) -> List[Dict[str, str]]:
        """
        Generate specific staging recommendations based on home characteristics.

        Args:
            home_type: "single_family", "condo", "townhome", "luxury"
            price_range: "under_300k", "300k_to_500k", "500k_to_1m", "over_1m"
            condition: "excellent", "good", "average", "dated"

        Returns:
            List of staging recommendations
        """
        recommendations = []

        # Universal recommendations
        recommendations.extend([
            {
                'action': 'Deep clean entire home',
                'priority': 'critical',
                'cost': '$200-500',
                'impact': 'High',
                'notes': 'Spotless cleanliness is non-negotiable'
            },
            {
                'action': 'Declutter and depersonalize',
                'priority': 'critical',
                'cost': '$0-200',
                'impact': 'High',
                'notes': 'Remove family photos, excess furniture, personal items'
            },
            {
                'action': 'Maximize natural light',
                'priority': 'high',
                'cost': '$0',
                'impact': 'Medium',
                'notes': 'Open blinds, clean windows, add mirrors'
            }
        ])

        # Price range specific
        if price_range in ["500k_to_1m", "over_1m"]:
            recommendations.append({
                'action': 'Professional staging',
                'priority': 'high',
                'cost': '$3,000-8,000',
                'impact': 'Very High',
                'notes': 'Expected in this price range, typically 5-15% higher sale price'
            })
        elif price_range == "300k_to_500k":
            recommendations.append({
                'action': 'Professional staging or premium DIY',
                'priority': 'medium',
                'cost': '$1,500-4,000',
                'impact': 'High',
                'notes': 'Consider staging main living areas at minimum'
            })

        # Condition specific
        if condition in ["average", "dated"]:
            recommendations.extend([
                {
                    'action': 'Fresh neutral paint throughout',
                    'priority': 'high',
                    'cost': '$2,000-5,000',
                    'impact': 'Very High',
                    'notes': 'One of highest ROI improvements, makes home feel updated'
                },
                {
                    'action': 'Update light fixtures',
                    'priority': 'medium',
                    'cost': '$500-2,000',
                    'impact': 'Medium',
                    'notes': 'Modern fixtures improve perception of home age'
                }
            ])

        # Home type specific
        if home_type == "luxury":
            recommendations.append({
                'action': 'Luxury landscaping and curb appeal',
                'priority': 'high',
                'cost': '$5,000-15,000',
                'impact': 'High',
                'notes': 'First impression critical at this price point'
            })
        else:
            recommendations.append({
                'action': 'Basic curb appeal improvements',
                'priority': 'high',
                'cost': '$500-2,000',
                'impact': 'High',
                'notes': 'Mulch, flowers, pressure wash, mailbox, house numbers'
            })

        return recommendations


def main():
    """Example usage of the StagingROICalculator."""

    # Example scenario: $400K home, needs updates, $20K budget
    current_value = 400000
    calculator = StagingROICalculator(current_value, market_type="balanced")

    # Define potential improvements
    improvements = [
        Improvement(
            name="Fresh interior paint (whole house)",
            category=ImprovementCategory.PAINT,
            estimated_cost=3500,
            estimated_value_increase=12000,
            impact_score=9,
            time_to_complete_days=5,
            priority_level="high"
        ),
        Improvement(
            name="Minor kitchen update (counters, paint, hardware)",
            category=ImprovementCategory.KITCHEN,
            estimated_cost=6000,
            estimated_value_increase=9000,
            impact_score=8,
            time_to_complete_days=10,
            priority_level="high"
        ),
        Improvement(
            name="Bathroom refresh (paint, fixtures, vanity)",
            category=ImprovementCategory.BATHROOM,
            estimated_cost=4000,
            estimated_value_increase=6000,
            impact_score=7,
            time_to_complete_days=7,
            priority_level="medium"
        ),
        Improvement(
            name="Landscaping and curb appeal",
            category=ImprovementCategory.CURB_APPEAL,
            estimated_cost=2500,
            estimated_value_increase=5000,
            impact_score=8,
            time_to_complete_days=3,
            priority_level="high"
        ),
        Improvement(
            name="Professional staging (3 months)",
            category=ImprovementCategory.STAGING,
            estimated_cost=5000,
            estimated_value_increase=15000,
            impact_score=9,
            time_to_complete_days=2,
            priority_level="medium"
        ),
        Improvement(
            name="Replace worn carpet with new",
            category=ImprovementCategory.FLOORING,
            estimated_cost=4500,
            estimated_value_increase=6000,
            impact_score=6,
            time_to_complete_days=3,
            priority_level="medium"
        ),
        Improvement(
            name="Repair leaky faucet and running toilet",
            category=ImprovementCategory.CRITICAL_REPAIR,
            estimated_cost=300,
            estimated_value_increase=500,
            impact_score=10,
            time_to_complete_days=1,
            priority_level="critical"
        )
    ]

    print("=== HOME STAGING ROI ANALYSIS ===\n")
    print(f"Current Home Value: ${current_value:,}")
    print(f"Market Type: {calculator.market_type}\n")

    # Prioritize by ROI
    print("=== IMPROVEMENTS PRIORITIZED BY ROI ===")
    prioritized = calculator.prioritize_improvements(improvements, sort_by="roi")
    for i, imp in enumerate(prioritized, 1):
        print(f"\n{i}. {imp['improvement_name']}")
        print(f"   Cost: ${imp['cost']:,.0f}")
        print(f"   Value Increase: ${imp['estimated_value_increase']:,.0f}")
        print(f"   ROI: {imp['roi_percentage']:.1f}%")
        print(f"   Impact Score: {imp['impact_score']}/10")
        print(f"   Priority: {imp['priority']}")

    # Optimize budget allocation
    print("\n\n=== BUDGET OPTIMIZATION ($20,000 budget) ===")
    budget_plan = calculator.optimize_budget_allocation(improvements, 20000)
    print(f"Total Budget: ${budget_plan['total_budget']:,.0f}")
    print(f"Allocated: ${budget_plan['allocated_budget']:,.0f}")
    print(f"Remaining: ${budget_plan['budget_remaining']:,.0f}")
    print(f"Total Value Increase: ${budget_plan['total_value_increase']:,.0f}")
    print(f"Overall ROI: {budget_plan['overall_roi_percentage']:.1f}%")
    print(f"\nRecommended Improvements ({budget_plan['number_of_improvements']}):")
    for imp in budget_plan['recommended_improvements']:
        print(f"  - {imp['name']}: ${imp['cost']:,.0f} → +${imp['value_increase']:,.0f}")

    # Strategy comparison
    print("\n\n=== STRATEGY COMPARISON ===")
    strategy_a = improvements[0:3]  # Paint, kitchen, bathroom
    strategy_b = [improvements[0], improvements[3], improvements[4]]  # Paint, curb appeal, staging

    comparison = calculator.compare_strategies(strategy_a, strategy_b)
    print("\nStrategy A (Paint + Kitchen + Bathroom):")
    print(f"  Cost: ${comparison['strategy_a']['total_cost']:,.0f}")
    print(f"  Value Increase: ${comparison['strategy_a']['total_value_increase']:,.0f}")
    print(f"  ROI: {comparison['strategy_a']['roi_percentage']:.1f}%")

    print("\nStrategy B (Paint + Curb Appeal + Staging):")
    print(f"  Cost: ${comparison['strategy_b']['total_cost']:,.0f}")
    print(f"  Value Increase: ${comparison['strategy_b']['total_value_increase']:,.0f}")
    print(f"  ROI: {comparison['strategy_b']['roi_percentage']:.1f}%")

    print(f"\nRecommendation: {comparison['recommendation']}")
    print(f"ROI Difference: {comparison['roi_difference']:.1f}%")


if __name__ == "__main__":
    main()
