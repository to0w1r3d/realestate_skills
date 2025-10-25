---
name: investment-property-calculator
description: Comprehensive investment analysis tool for calculating ROI, cap rates, cash flow projections, and deal evaluation for rental properties
---

# Investment Property Calculator

A professional-grade investment property analysis system designed for real estate investors to evaluate rental property deals with precision. This skill provides detailed financial modeling, cash-on-cash return calculations, cap rate analysis, expense projections, and long-term wealth building scenarios to help investors make data-driven acquisition decisions.

## Capabilities

- **Cash Flow Analysis**: Calculate monthly and annual net operating income with detailed expense breakdowns
- **Return Metrics**: Compute cap rate, cash-on-cash return, ROI, and internal rate of return (IRR)
- **Expense Modeling**: Estimate operating expenses including property taxes, insurance, maintenance, vacancy, property management
- **Financing Scenarios**: Compare different loan structures, down payments, and interest rates
- **Rental Income Projection**: Market rent analysis with comparable rental data and income potential
- **Appreciation Modeling**: Project property value appreciation over 5, 10, and 30-year holding periods
- **Tax Benefit Analysis**: Estimate depreciation deductions and tax advantages of real estate ownership
- **Deal Scoring**: Evaluate whether a property meets investment criteria (1% rule, 50% rule, etc.)
- **Exit Strategy Planning**: Calculate potential profits from sale, 1031 exchange considerations, and refinance scenarios

## How to Use

1. **Input Property Details**: Enter purchase price, property type, bedrooms/bathrooms, square footage, and condition
2. **Enter Financing Terms**: Specify down payment, interest rate, loan term, and closing costs
3. **Estimate Income**: Provide market rent data and occupancy assumptions
4. **Calculate Expenses**: Input or estimate taxes, insurance, maintenance, management fees, utilities, HOA
5. **Run Analysis**: Generate comprehensive investment report with all key metrics
6. **Compare Scenarios**: Evaluate multiple financing options or holding period strategies
7. **Make Decision**: Use ROI thresholds and investment criteria to determine if deal qualifies

## Input Format

The skill works with various input types:

- **Property Information**: Address, purchase price, property type (SFR, duplex, multi-family), beds/baths, sqft, age, condition
- **Financing Details**: Down payment amount/percentage, interest rate, loan term, closing costs, points
- **Income Data**: Monthly rent (or market rent comps), other income (laundry, parking, storage)
- **Operating Expenses**: Property tax, insurance, HOA, utilities, maintenance, vacancy rate, property management fee
- **Market Assumptions**: Appreciation rate, rent growth rate, inflation, exit timeline

## Output Format

Outputs include:

- **Investment Summary**: Purchase price, financing structure, total cash required
- **Monthly Cash Flow Statement**: Gross rent, expenses breakdown, net monthly cash flow
- **Annual Projections**: Year 1-5 income, expenses, cash flow with growth assumptions
- **Return Metrics**: Cap rate, cash-on-cash return, total ROI, annualized return
- **Deal Analysis**: Pass/fail on investment rules (1% rule, 50% rule, minimum CoC return)
- **Tax Benefits**: Estimated annual depreciation deduction and tax savings
- **Equity Build**: Loan paydown schedule and equity accumulation over time
- **Exit Scenarios**: Projected sale proceeds at 5, 10, and 30-year marks

## Example Usage

"Analyze this investment property: $350K purchase price, 3bd/2ba single-family rental, estimated market rent $2,200/month. I'm putting 25% down at 7% interest. Property taxes $4,200/year, insurance $1,500/year. What's my cash-on-cash return and monthly cash flow?"

"Compare two financing scenarios for a $425K duplex: Scenario A = 20% down at 6.75%, Scenario B = 25% down at 6.5%. Market rent is $1,800/unit (2 units). Which gives better cash-on-cash return?"

"Evaluate if this deal meets my criteria: Purchase price $280K, market rent $1,950/month, needs $15K in repairs. I want minimum 8% cash-on-cash return and 1% rule compliance. Property taxes are 1.2%, insurance $1,200/year, budget 10% for maintenance and 5% for vacancy."

"Project the 10-year wealth building potential of this property: $400K purchase, $2,500/month rent, $500/month expenses, 3% annual appreciation, 2% annual rent growth, 30-year mortgage at 7%. What's my total return if I sell in 10 years?"

## Scripts

- `investment_analyzer.py`: Calculates all investment metrics including cap rate, cash-on-cash return, ROI, monthly cash flow projections, expense ratios, and multi-year wealth building scenarios with appreciation and loan amortization

## Best Practices

1. **Use conservative estimates** - overestimate expenses and vacancy, underestimate rent to build safety margin
2. **Apply the 1% rule** - monthly rent should be at least 1% of purchase price for strong cash flow properties
3. **Follow the 50% rule** - expect operating expenses to consume roughly 50% of gross rent (excluding mortgage)
4. **Factor in vacancy** - use 5-10% vacancy rate even if market is tight; vacancies happen
5. **Budget for CapEx** - set aside capital expenditure reserves for major replacements (roof, HVAC, etc.)
6. **Verify rent comps** - use actual comparable rentals, not owner estimates or outdated listings
7. **Calculate true returns** - include ALL costs (closing, repairs, holding) in your cash invested figure
8. **Plan for exit** - know your strategy before buying (long-term hold, value-add flip, 1031 exchange)

## Limitations

- Calculations are projections based on assumptions - actual results may vary significantly
- Cannot predict future market conditions, rental demand, or property appreciation
- Expense estimates are general guidelines - actual costs vary by property and market
- Does not include one-time repair costs or capital improvements in standard analysis (must be added separately)
- Tax benefit calculations are estimates - consult CPA for specific tax situation
- Does not account for property-specific issues (foundation, environmental, structural)
- Assumes consistent occupancy and rent collection - problem tenants can dramatically impact returns
- Market rent data must be provided by user - cannot access real-time rental comps
- Does not replace professional underwriting or due diligence process
