---
name: Buyer Property Analyzer
description: Comprehensive property analysis and buyer guidance system for evaluating listings, calculating affordability, and making informed purchase decisions
---

# Buyer Property Analyzer

A comprehensive skill designed to guide home buyers through the entire property evaluation process, from initial budget analysis to final offer strategy. This skill combines market intelligence, financial calculations, and strategic insights to help buyers make informed decisions in any market condition.

## Capabilities

- **Affordability Analysis**: Calculate precise debt-to-income ratios, monthly payment capacity, and down payment scenarios
- **Property Evaluation**: Assess listings against buyer criteria with detailed scoring and red flag identification
- **Market Intelligence**: Provide current market condition analysis, neighborhood comparisons, and price trend insights
- **Comparable Sales Analysis**: Generate detailed comps with price per square foot, days on market, and value assessment
- **Offer Strategy Development**: Create data-driven negotiation strategies with price recommendations and contingency guidance
- **Process Navigation**: Step-by-step guidance through pre-approval, inspections, and closing timeline
- **Needs Assessment**: Prioritize must-haves vs. nice-to-haves based on lifestyle, commute, schools, and resale potential

## How to Use

1. **Initial Buyer Consultation**: Start by gathering buyer's financial information, priorities, and timeline
2. **Budget Analysis**: Use the affordability calculator to determine realistic price range and monthly payment capacity
3. **Market Education**: Analyze current market conditions and target neighborhoods with specific data points
4. **Property Evaluation**: For each listing, assess fit against criteria, identify concerns, and estimate true value
5. **Offer Preparation**: Develop negotiation strategy based on market conditions, comparable sales, and buyer leverage

## Input Format

The skill works with various input types:

- **Buyer Profile**: Budget, income, debts, down payment, credit score, priorities, timeline
- **Property Listings**: Address, list price, square footage, bedrooms/bathrooms, features, DOM
- **Market Data**: Recent sales, active listings, price trends, days on market statistics
- **Neighborhood Info**: Schools, amenities, commute times, demographics
- **Financial Scenarios**: "What if" questions about different price points or down payments

## Output Format

Outputs include:

- **Affordability Reports**: DTI calculations, monthly payment breakdowns, various down payment scenarios
- **Property Analysis Reports**: Scoring against criteria, pros/cons lists, red flags, comparable sales
- **Market Condition Summaries**: Buyer vs. seller market indicators, negotiation leverage assessment
- **Offer Strategy Recommendations**: Suggested offer price, contingencies, escalation clauses, timeline
- **Comparative Neighborhood Analysis**: Side-by-side comparisons with data-driven insights

## Example Usage

"I have a buyer with $12,000/month gross income, $400 in monthly debts, $60,000 for down payment, and excellent credit. What's their realistic price range and monthly payment?"

"Analyze this listing at $425,000 - 3bd/2ba, 1,800 sqft, built 2005, 45 days on market. Buyer wants move-in ready, good schools, under 30-minute commute to downtown. Is this a good fit?"

"Compare the neighborhoods of Westlake, Riverside, and Oak Hills for a family with two elementary-age kids, $500K budget, prioritizing schools and resale value."

"Generate an offer strategy for a property listed at $380,000 in a seller's market. Recent comps show similar homes selling for $370K-$390K within 2 weeks of listing."

## Scripts

- `affordability_calculator.py`: Calculates debt-to-income ratios, maximum purchase price, monthly payment scenarios, and down payment impacts with full amortization

## Best Practices

1. **Always start with affordability analysis** before showing properties - it sets realistic expectations and builds trust
2. **Update market data regularly** - use the most recent 3-6 months of sales data for accurate comparisons
3. **Prioritize must-haves early** - helps narrow search and prevents decision fatigue
4. **Consider resale value** - evaluate properties not just for today's needs but future marketability
5. **Document everything** - keep detailed notes on each property evaluation for later comparison
6. **Use comparable sales strategically** - select comps that are truly similar in size, condition, location, and age

## Limitations

- Cannot access real-time MLS data - requires manual input of listing and sales information
- Property condition assessment is based on listing descriptions and photos - professional inspection always recommended
- Market trend predictions are estimates based on historical data - cannot guarantee future appreciation
- Does not replace licensed appraisal for final valuation
- Cannot provide specific lender recommendations or loan pre-approvals
- Assumes honest and complete information from buyers about finances and priorities
