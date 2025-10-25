---
name: Seller CMA Generator
description: Professional Comparative Market Analysis tool for pricing strategy, market positioning, and seller consultation with data-driven insights
---

# Seller CMA Generator

A comprehensive Comparative Market Analysis (CMA) system designed to help real estate professionals create professional pricing strategies for seller clients. This skill combines market data analysis, competitive positioning, pricing psychology, and strategic marketing recommendations to maximize seller success in any market condition.

## Capabilities

- **Professional CMA Reports**: Generate detailed comparative market analysis with 3-6 month sales history
- **Pricing Strategy Development**: Calculate optimal list price using multiple methodologies (price per sqft, adjustment method, market positioning)
- **Active Competition Analysis**: Evaluate competing listings and position property strategically
- **Market Timing Recommendations**: Analyze seasonal trends, inventory levels, and optimal listing windows
- **Property Positioning**: Identify unique selling propositions and target buyer personas
- **Days on Market Predictions**: Estimate absorption rate based on price point and market conditions
- **Preparation Recommendations**: Suggest high-ROI improvements, staging priorities, and pre-listing actions
- **Marketing Strategy**: Create listing description optimization and multi-channel marketing plans

## How to Use

1. **Gather Property Information**: Collect subject property details (address, beds/baths, sqft, features, condition, upgrades)
2. **Compile Market Data**: Input recent sales (sold in last 3-6 months), active listings, and expired/withdrawn listings
3. **Run CMA Analysis**: Generate comprehensive analysis with comparable adjustments and pricing recommendations
4. **Develop Pricing Strategy**: Review suggested pricing tiers (aggressive, moderate, conservative) based on seller timeline
5. **Create Marketing Plan**: Generate listing strategy, target buyer identification, and preparation priorities
6. **Present to Seller**: Use outputs to create professional presentation with data-driven recommendations

## Input Format

The skill works with various input types:

- **Subject Property**: Address, bedrooms, bathrooms, square footage, lot size, year built, condition, upgrades, unique features
- **Sold Comparables**: Recent sales with address, sale price, sale date, DOM, sqft, beds/baths, condition notes
- **Active Listings**: Current competition with list price, DOM, sqft, beds/baths, features, showing feedback
- **Market Context**: Total inventory, absorption rate, price trends, seasonal factors
- **Seller Goals**: Timeline urgency, motivation level, bottom line price, preferred closing date

## Output Format

Outputs include:

- **CMA Summary Report**: Comparable sales grid with adjustments, price per sqft analysis, value range estimation
- **Pricing Recommendations**: Multiple pricing scenarios with predicted DOM and probability of sale at each price
- **Competitive Positioning**: Analysis of how subject property compares to active competition
- **Preparation Checklist**: Prioritized list of repairs, improvements, staging recommendations with ROI estimates
- **Marketing Strategy**: Listing description, target buyer profile, photo priorities, showing strategy
- **Market Condition Summary**: Buyer vs. seller market indicators, trend analysis, timing recommendations

## Example Usage

"Generate a CMA for 456 Maple Avenue - 4bd/2ba, 2,200 sqft, built 1995, updated kitchen and bathrooms, excellent condition. Recent sales in the neighborhood: 123 Oak sold for $485K (2,150 sqft, 45 DOM), 789 Pine sold for $510K (2,300 sqft, 18 DOM), 321 Elm sold for $465K (2,100 sqft, 62 DOM). Seller wants to list within 2 weeks and close in 60 days."

"Compare my listing at 789 Sunset Drive with active competition: 3 similar homes currently listed at $425K (90 DOM), $439K (15 DOM), and $459K (5 DOM). My property has 2,000 sqft, 3bd/2.5ba, renovated 2022, smart home features. What's the optimal pricing strategy?"

"Analyze market timing for listing a $650K property in Riverside neighborhood. Historical data shows average DOM: January=45, February=38, March=25, April=15, May=12, June=18. Current inventory: 42 active listings, 12 pending. Seller is flexible on timing - when should we list?"

"Create a preparation plan for a dated property: original 1985 finishes, worn carpet, outdated bathrooms, overgrown landscaping, good bones. Seller has $15K budget for improvements. Comparable updated homes sell for $380K-$420K, dated homes sell for $320K-$350K. What improvements give best ROI?"

## Scripts

- `cma_analyzer.py`: Calculates price per square foot, applies comparable adjustments, generates pricing recommendations, and predicts days on market based on pricing strategy

## Best Practices

1. **Use truly comparable sales** - within 1 mile, sold in last 3-6 months, similar size (within 20%), similar condition and features
2. **Make realistic adjustments** - typically $25-75 per sqft for upgrades, $5-15K for garage/bedroom, $10-30K for condition differences
3. **Consider market velocity** - fast markets need competitive pricing, slow markets allow for testing higher prices
4. **Document everything** - keep notes on why you selected each comp and how you made adjustments
5. **Update regularly** - refresh CMA every 2-3 weeks if property hasn't sold, adjust pricing as needed
6. **Be honest about condition** - overpricing a dated property leads to DOM accumulation and eventual price reductions
7. **Include expired listings** - analyze why similar properties failed to sell (usually overpricing)

## Limitations

- Cannot access real-time MLS data - requires manual input of sales and listing information
- Comparable adjustments are estimates based on typical market values - actual buyer perception may vary
- Market condition predictions are based on historical trends - unexpected events can shift dynamics
- Does not replace professional BPO or certified appraisal for legal purposes
- Pricing recommendations assume property is properly marketed and shows well
- Cannot account for unique property features that may attract premium buyers
- Does not include specific vendor recommendations for repairs or staging services
