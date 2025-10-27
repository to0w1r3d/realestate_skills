---
name: offer-negotiation-analyzer
description: Strategic offer evaluation and negotiation advisor for analyzing offers, developing counteroffer strategies, and navigating complex deal structures to maximize seller outcomes
---

# Offer Negotiation Analyzer

A comprehensive negotiation strategy system designed to help sellers and agents evaluate offers beyond just price, develop data-driven counteroffer strategies, and navigate complex multiple-offer situations. This skill combines financial analysis, risk assessment, buyer motivation evaluation, and strategic negotiation tactics to maximize seller outcomes while minimizing deal fall-through risk.

## Capabilities

- **Comprehensive Offer Evaluation**: Analyze offers across 15+ dimensions beyond just price (financing strength, contingencies, timeline, buyer motivation)
- **Net Proceeds Calculation**: Calculate true net proceeds after commissions, closing costs, seller concessions, and repairs
- **Offer Comparison Matrix**: Side-by-side comparison of multiple offers with weighted scoring
- **Counteroffer Strategy**: Develop strategic counteroffer approaches based on buyer motivation and market leverage
- **Contingency Analysis**: Evaluate risk level of inspection, appraisal, financing, and sale contingencies
- **Multiple Offer Tactics**: Navigate bidding wars with escalation clauses, highest and best requests, deadline strategies
- **Buyer Strength Assessment**: Rate buyer financial strength based on down payment, pre-approval quality, and proof of funds
- **Timeline Analysis**: Evaluate closing timeline fit with seller needs and market conditions
- **Deal Structure Optimization**: Identify creative terms that increase deal attractiveness without reducing net proceeds
- **Risk Assessment**: Calculate probability of successful closing based on offer terms and buyer profile

## How to Use

1. **Input Offer Details**: Enter all offer terms including price, financing, earnest money, contingencies, timeline, and concessions requested
2. **Provide Context**: Share seller priorities, market conditions, property issues, and timeline constraints
3. **Run Analysis**: Generate comprehensive offer evaluation with scoring and risk assessment
4. **Compare Multiple Offers**: If multiple offers, create comparison matrix with recommendations
5. **Develop Strategy**: Receive counteroffer recommendations or acceptance/rejection guidance
6. **Execute Negotiation**: Implement strategy and analyze subsequent counteroffers from buyers

## Input Format

The skill works with various input types:

- **Offer Terms**: Purchase price, earnest money, down payment, loan type, closing timeline, expiration deadline
- **Contingencies**: Inspection period, appraisal, financing, home sale, specific contingencies
- **Concessions**: Seller-paid closing costs, repairs, home warranty, appliances, rate buy-down
- **Buyer Profile**: Pre-approval letter quality, proof of funds, lender reputation, cash vs. financed
- **Seller Context**: List price, days on market, motivation level, timeline needs, bottom line
- **Market Conditions**: Seller's market, balanced, or buyer's market, competing offers

## Output Format

Outputs include:

- **Offer Score**: Overall offer strength rating (1-100 scale) with component breakdown
- **Net Proceeds Calculation**: Actual money to seller after all costs and concessions
- **Risk Assessment**: Probability of closing (high/medium/low risk) with specific concerns
- **Strengths & Weaknesses**: Clear analysis of what's good and bad about each offer
- **Counteroffer Recommendations**: Specific terms to counter, rationale, and strategic approach
- **Multiple Offer Strategy**: Highest and best request templates, escalation clause guidance
- **Decision Matrix**: Clear accept/counter/reject recommendation with reasoning
- **Negotiation Talking Points**: Key arguments and leverage points for agent presentation

## Example Usage

"Evaluate this offer: $475K purchase price (list $485K), 20% down conventional financing, 10-day inspection, waived appraisal contingency, 30-day close, $3K seller concession for closing costs. Buyer pre-approved with local lender, $10K earnest money. Should we accept or counter?"

"Compare two offers: Offer A = $500K cash, 14-day close, no contingencies, as-is. Offer B = $520K conventional, 10% down, inspection and appraisal contingencies, $5K seller concessions, 45-day close. Which is actually better?"

"Multiple offer situation: received 7 offers ranging from $380K-$425K on property listed at $399K. How do we handle highest and best? What strategy maximizes our outcome? Should we take the highest price or best terms?"

"Counteroffer strategy: Offer came in at $450K on $475K list. Buyer wants $8K in concessions and 60-day close. We need to close in 45 days max. How do we counter to get closer to ask price and shorter timeline?"

## Scripts

- `offer_analyzer.py`: Calculates net proceeds, scores offers across multiple dimensions, compares multiple offers, assesses closing risk, and generates negotiation recommendations with weighted scoring algorithms

## Best Practices

1. **Look beyond price** - A $10K higher offer with weak financing may net less than a lower cash offer
2. **Calculate true net proceeds** - Always factor in concessions, repairs, and closing costs for accurate comparison
3. **Assess buyer financial strength** - Pre-approval quality, down payment size, and proof of funds matter more than price
4. **Evaluate contingency risk** - Each contingency is a potential exit point for buyer; assess which are reasonable vs. risky
5. **Consider timeline alignment** - An offer that matches your timeline is worth negotiating for
6. **Don't counter too aggressively** - Leaving room for negotiation builds goodwill and keeps deals alive
7. **Use deadlines strategically** - Short expiration times create urgency but can backfire if buyers walk
8. **Document everything** - Keep clear records of all offers, counteroffers, and communications
9. **In multiple offers, set clear deadline** - Highest and best requests need firm deadlines (24-48 hours typical)
10. **Know your bottom line** - Decide minimum acceptable terms before entering negotiations

## Limitations

- Offer analysis is based on standard terms - cannot account for highly unusual or creative deal structures
- Buyer motivation assessment is based on offer terms - actual buyer psychology may differ
- Risk assessments are probability estimates - any deal can fall through for unforeseen reasons
- Does not replace professional legal or tax advice for complex transactions
- Net proceeds calculations are estimates - actual closing costs vary by location and title company
- Cannot predict appraisal outcomes or inspection findings
- Does not account for seller's personal circumstances beyond timeline and bottom line provided
- Counteroffer recommendations are strategic guidance - not guaranteed to result in acceptance
- Multiple offer strategies assume arms-length transactions - may not apply to unique situations
- Cannot provide specific legal contract language or review actual purchase agreements
