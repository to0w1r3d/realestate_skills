"""
Listing Marketing Optimizer

Generates optimized listing descriptions, identifies target buyers, prioritizes
features, and creates marketing strategies for real estate listings.
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from collections import Counter
import re


@dataclass
class PropertyListing:
    """Represents a property listing with marketing details."""
    bedrooms: int
    bathrooms: float
    square_feet: int
    price: float
    property_type: str  # single_family, condo, townhome, luxury, etc.
    year_built: int
    key_features: List[str]
    location_benefits: List[str]
    recent_updates: List[str]
    unique_selling_points: List[str]
    neighborhood: str
    style: str = ""  # craftsman, modern, traditional, etc.


class ListingOptimizer:
    """Optimizes listing marketing content and strategy."""

    # Power words for real estate marketing
    POWER_WORDS = [
        "stunning", "exquisite", "impeccable", "meticulously", "pristine",
        "luxurious", "spacious", "charming", "elegant", "sophisticated",
        "sought-after", "rare", "exceptional", "remarkable", "breathtaking",
        "masterfully", "beautifully", "thoughtfully", "perfectly", "ideally"
    ]

    # Feature importance scores (1-10 scale)
    FEATURE_IMPORTANCE = {
        'updated_kitchen': 9,
        'renovated_bathroom': 8,
        'hardwood_floors': 7,
        'open_floor_plan': 9,
        'natural_light': 8,
        'outdoor_space': 7,
        'garage': 6,
        'pool': 7,
        'smart_home': 6,
        'energy_efficient': 5,
        'walk_in_closet': 6,
        'fireplace': 5,
        'view': 8,
        'new_roof': 4,
        'new_hvac': 4,
        'storage': 5,
        'home_office': 7,
        'basement': 6,
        'high_ceilings': 7,
        'modern_finishes': 8,
        'granite_counters': 6,
        'stainless_appliances': 6,
        'large_lot': 7,
        'cul_de_sac': 6,
        'good_schools': 9,
        'walkable': 8,
        'low_hoa': 7,
        'no_hoa': 8,
        'new_construction': 7,
        'move_in_ready': 8
    }

    # SEO keywords for different property types
    SEO_KEYWORDS = {
        'single_family': [
            'family home', 'single family', 'house for sale', 'residential',
            'yard', 'bedrooms', 'neighborhood', 'schools'
        ],
        'condo': [
            'condo', 'condominium', 'downtown', 'urban living', 'low maintenance',
            'amenities', 'walkable', 'city life'
        ],
        'luxury': [
            'luxury', 'estate', 'custom', 'high-end', 'premium', 'exclusive',
            'gated', 'resort-style', 'designer'
        ],
        'townhome': [
            'townhome', 'townhouse', 'attached', 'low maintenance', 'community',
            'modern', 'contemporary'
        ]
    }

    def __init__(self, property_listing: PropertyListing):
        """
        Initialize optimizer with property listing.

        Args:
            property_listing: PropertyListing object with property details
        """
        self.listing = property_listing

    def identify_target_buyers(self) -> List[Dict[str, any]]:
        """
        Identify likely target buyer personas based on property characteristics.

        Returns:
            List of buyer persona dictionaries
        """
        personas = []

        # Young Professionals
        if (self.listing.property_type in ['condo', 'townhome'] and
            self.listing.bedrooms <= 2 and
            'walkable' in [f.lower() for f in self.listing.location_benefits]):
            personas.append({
                'persona': 'Young Professionals',
                'characteristics': [
                    'Age 25-35',
                    'Dual income, no kids',
                    'Values convenience and lifestyle',
                    'Low maintenance preference'
                ],
                'messaging_focus': [
                    'Walkability to restaurants and entertainment',
                    'Low maintenance lifestyle',
                    'Modern finishes and amenities',
                    'Investment potential'
                ],
                'emotional_appeal': 'Freedom to enjoy life without home maintenance burdens'
            })

        # Growing Families
        if (self.listing.bedrooms >= 3 and
            'schools' in ' '.join(self.listing.location_benefits).lower()):
            personas.append({
                'persona': 'Growing Families',
                'characteristics': [
                    'Age 30-45',
                    'Children or planning children',
                    'School quality is priority',
                    'Long-term thinking'
                ],
                'messaging_focus': [
                    'Top-rated schools',
                    'Safe neighborhood',
                    'Space for family activities',
                    'Yard for children and pets'
                ],
                'emotional_appeal': 'Perfect place to raise your family and create lasting memories'
            })

        # Retirees/Empty Nesters
        if (self.listing.bedrooms <= 3 and
            self.listing.property_type in ['condo', 'single_family'] and
            'low maintenance' in ' '.join(self.listing.key_features).lower()):
            personas.append({
                'persona': 'Retirees/Empty Nesters',
                'characteristics': [
                    'Age 55+',
                    'Downsizing from larger home',
                    'Values comfort and convenience',
                    'Quality over quantity'
                ],
                'messaging_focus': [
                    'Single-level or elevator access',
                    'Low maintenance',
                    'Walkability to services',
                    'Community amenities'
                ],
                'emotional_appeal': 'Enjoy your retirement in comfort without the upkeep burden'
            })

        # Investors
        if (self.listing.property_type in ['condo', 'townhome', 'multi_family'] and
            self.listing.price < 400000):
            personas.append({
                'persona': 'Real Estate Investors',
                'characteristics': [
                    'ROI focused',
                    'Rental income potential',
                    'Low maintenance preference',
                    'Appreciation potential'
                ],
                'messaging_focus': [
                    'Rental demand in area',
                    'Cash flow potential',
                    'Low maintenance costs',
                    'Market appreciation trends'
                ],
                'emotional_appeal': 'Build wealth through smart real estate investment'
            })

        # Luxury Buyers
        if self.listing.price > 800000 or self.listing.property_type == 'luxury':
            personas.append({
                'persona': 'Luxury Buyers',
                'characteristics': [
                    'High net worth',
                    'Discerning taste',
                    'Values exclusivity',
                    'Appreciates craftsmanship'
                ],
                'messaging_focus': [
                    'Unique architectural features',
                    'Premium materials and finishes',
                    'Exclusive location',
                    'Lifestyle amenities'
                ],
                'emotional_appeal': 'Experience the pinnacle of refined living'
            })

        return personas if personas else [{
            'persona': 'General Homebuyers',
            'characteristics': ['Diverse demographics', 'Various priorities'],
            'messaging_focus': ['Property highlights', 'Location benefits', 'Value proposition'],
            'emotional_appeal': 'Find your perfect home'
        }]

    def prioritize_features(self) -> List[Dict[str, any]]:
        """
        Prioritize property features by marketing importance.

        Returns:
            Sorted list of features with importance scores
        """
        all_features = (
            self.listing.key_features +
            self.listing.recent_updates +
            self.listing.unique_selling_points
        )

        feature_scores = []

        for feature in all_features:
            feature_lower = feature.lower()

            # Find matching importance score
            importance = 5  # default
            for key, score in self.FEATURE_IMPORTANCE.items():
                if key.replace('_', ' ') in feature_lower:
                    importance = score
                    break

            feature_scores.append({
                'feature': feature,
                'importance_score': importance,
                'category': self._categorize_feature(feature)
            })

        # Sort by importance
        feature_scores.sort(key=lambda x: x['importance_score'], reverse=True)

        return feature_scores

    def _categorize_feature(self, feature: str) -> str:
        """Categorize a feature into marketing categories."""
        feature_lower = feature.lower()

        if any(word in feature_lower for word in ['kitchen', 'appliance', 'counter', 'cabinet']):
            return 'Kitchen'
        elif any(word in feature_lower for word in ['bathroom', 'bath', 'shower', 'tub']):
            return 'Bathroom'
        elif any(word in feature_lower for word in ['floor', 'carpet', 'tile', 'hardwood']):
            return 'Flooring'
        elif any(word in feature_lower for word in ['outdoor', 'yard', 'patio', 'deck', 'landscap']):
            return 'Outdoor'
        elif any(word in feature_lower for word in ['school', 'walkable', 'downtown', 'commute']):
            return 'Location'
        elif any(word in feature_lower for word in ['smart', 'technology', 'automated']):
            return 'Technology'
        else:
            return 'General'

    def generate_headlines(self, count: int = 5) -> List[str]:
        """
        Generate compelling headline options for listing.

        Args:
            count: Number of headlines to generate

        Returns:
            List of headline options
        """
        headlines = []

        # Get top features
        top_features = self.prioritize_features()[:3]

        # Style-based headline
        if self.listing.style:
            headlines.append(
                f"{self.listing.style.title()} {self.listing.property_type.replace('_', ' ').title()} "
                f"in {self.listing.neighborhood}"
            )

        # Feature-focused headline
        if top_features:
            top_feature = top_features[0]['feature']
            headlines.append(
                f"Stunning {self.listing.bedrooms}BR/{self.listing.bathrooms}BA with {top_feature}"
            )

        # Location-based headline
        location_features = [f for f in self.listing.location_benefits if f]
        if location_features:
            headlines.append(
                f"Prime {self.listing.neighborhood} Location - {location_features[0]}"
            )

        # Update/condition headline
        if self.listing.recent_updates:
            headlines.append(
                f"Completely Updated {self.listing.property_type.replace('_', ' ').title()} - "
                f"Move-In Ready"
            )

        # Value proposition headline
        headlines.append(
            f"Rare Opportunity in {self.listing.neighborhood} - "
            f"{self.listing.square_feet:,} SqFt of Refined Living"
        )

        # Lifestyle headline
        if 'walkable' in ' '.join(self.listing.location_benefits).lower():
            headlines.append(
                f"Live, Work, Play - Walkable {self.listing.neighborhood} Lifestyle"
            )

        # Scarcity headline
        headlines.append(
            f"Don't Miss This {self.listing.bedrooms} Bedroom Gem in Sought-After {self.listing.neighborhood}"
        )

        return headlines[:count]

    def generate_listing_description(
        self,
        length: str = "medium",
        tone: str = "professional"
    ) -> str:
        """
        Generate optimized listing description.

        Args:
            length: "short" (100-150 words), "medium" (200-300 words), "long" (400+ words)
            tone: "professional", "casual", "luxury"

        Returns:
            Formatted listing description
        """
        # Get prioritized features
        features = self.prioritize_features()
        top_features = features[:5]

        # Get target buyers for messaging
        buyers = self.identify_target_buyers()
        primary_buyer = buyers[0] if buyers else None

        # Build description
        description_parts = []

        # Opening hook (emotional appeal)
        if tone == "luxury":
            opening = f"Welcome to an extraordinary {self.listing.style} masterpiece in the heart of {self.listing.neighborhood}. "
        elif tone == "casual":
            opening = f"You're going to love this {self.listing.style} {self.listing.property_type.replace('_', ' ')} in {self.listing.neighborhood}! "
        else:
            opening = f"Discover exceptional living in this {self.listing.style} {self.listing.property_type.replace('_', ' ')} located in desirable {self.listing.neighborhood}. "

        description_parts.append(opening)

        # Key specs
        specs = (
            f"This {self.listing.bedrooms} bedroom, {self.listing.bathrooms} bathroom home offers "
            f"{self.listing.square_feet:,} square feet of thoughtfully designed living space."
        )
        description_parts.append(specs)

        if length in ["medium", "long"]:
            # Feature highlights
            feature_intro = "\n\nProperty highlights include:"
            description_parts.append(feature_intro)

            for feat in top_features[:5]:
                description_parts.append(f"\n• {feat['feature']}")

        if length == "long":
            # Location benefits
            if self.listing.location_benefits:
                location_section = "\n\nLocation benefits:"
                description_parts.append(location_section)
                for benefit in self.listing.location_benefits[:4]:
                    description_parts.append(f"\n• {benefit}")

            # Recent updates
            if self.listing.recent_updates:
                updates_section = "\n\nRecent updates and improvements:"
                description_parts.append(updates_section)
                for update in self.listing.recent_updates[:4]:
                    description_parts.append(f"\n• {update}")

        # Closing CTA
        if primary_buyer:
            emotional_close = f"\n\n{primary_buyer['emotional_appeal']}. "
        else:
            emotional_close = "\n\nThis is the home you've been waiting for. "

        cta = "Schedule your private showing today!"
        description_parts.append(emotional_close + cta)

        return ''.join(description_parts)

    def create_marketing_timeline(self, weeks_until_listing: int = 2) -> List[Dict[str, any]]:
        """
        Create week-by-week marketing timeline.

        Args:
            weeks_until_listing: Weeks before listing goes live

        Returns:
            List of weekly activities
        """
        timeline = []

        # Pre-listing phase
        if weeks_until_listing >= 2:
            timeline.append({
                'week': -2,
                'phase': 'Pre-Listing Preparation',
                'activities': [
                    'Complete all staging and improvements',
                    'Schedule professional photography',
                    'Order property inspection (if offering pre-listing inspection)',
                    'Gather all property documentation'
                ],
                'deliverables': ['Staged and photo-ready property']
            })

            timeline.append({
                'week': -1,
                'phase': 'Content Creation',
                'activities': [
                    'Professional photos and video shoot',
                    'Write listing description and marketing copy',
                    'Create virtual tour or 3D walkthrough',
                    'Design property flyers and marketing materials',
                    'Set up MLS listing (ready to launch)'
                ],
                'deliverables': ['All marketing materials complete']
            })

        # Launch week
        timeline.append({
            'week': 0,
            'phase': 'Launch Week - Maximum Visibility',
            'activities': [
                'Activate MLS listing (Thursday ideal)',
                'Syndicate to Zillow, Realtor.com, Redfin',
                'Send email blast to agent network',
                'Post to social media channels',
                'Send to sphere of influence',
                'Schedule coming soon open house (weekend)',
                'Place yard sign and directional signs'
            ],
            'deliverables': ['Full market exposure achieved']
        })

        # Week 1
        timeline.append({
            'week': 1,
            'phase': 'High Activity - Generate Offers',
            'activities': [
                'Host open house(s) - Weekend',
                'Accommodate all showing requests promptly',
                'Monitor online engagement and inquiries',
                'Gather showing feedback',
                'Broker tour if applicable',
                'Boost social media posts',
                'Follow up with interested buyers/agents'
            ],
            'deliverables': ['Maximize showings and generate offers']
        })

        # Week 2-3
        timeline.append({
            'week': 2,
            'phase': 'Sustained Momentum',
            'activities': [
                'Continue accommodating showings',
                'Post fresh social media content',
                'Send reminder to agent network',
                'Monitor market feedback',
                'Consider second open house if needed',
                'Update listing with any new photos/info'
            ],
            'deliverables': ['Maintain showing activity']
        })

        # Week 4+
        timeline.append({
            'week': 4,
            'phase': 'Strategy Evaluation',
            'activities': [
                'Review showing count and feedback',
                'Analyze web traffic and engagement',
                'Evaluate pricing if no offers',
                'Consider marketing refresh',
                'New photos or description update if needed',
                'Targeted outreach to specific buyer agents'
            ],
            'deliverables': ['Strategic adjustments if necessary']
        })

        return timeline

    def generate_seo_keywords(self) -> List[str]:
        """
        Generate SEO keywords for listing.

        Returns:
            List of relevant keywords
        """
        keywords = []

        # Base property type keywords
        prop_type = self.listing.property_type
        if prop_type in self.SEO_KEYWORDS:
            keywords.extend(self.SEO_KEYWORDS[prop_type])

        # Location keywords
        keywords.extend([
            self.listing.neighborhood,
            f"{self.listing.neighborhood} real estate",
            f"homes for sale {self.listing.neighborhood}"
        ])

        # Bedroom count keywords
        keywords.append(f"{self.listing.bedrooms} bedroom home")
        keywords.append(f"{self.listing.bedrooms}BR/{self.listing.bathrooms}BA")

        # Feature-based keywords
        for feature in self.listing.key_features[:3]:
            keywords.append(feature.lower())

        return keywords


def main():
    """Example usage of the ListingOptimizer."""

    # Example property
    listing = PropertyListing(
        bedrooms=3,
        bathrooms=2.0,
        square_feet=1850,
        price=485000,
        property_type="single_family",
        year_built=1925,
        style="craftsman bungalow",
        neighborhood="Historic Downtown",
        key_features=[
            "Hardwood floors throughout",
            "Chef's kitchen with marble counters",
            "Original craftsman details",
            "Private backyard with mature trees",
            "Two-car detached garage"
        ],
        location_benefits=[
            "Walkable to downtown shops and restaurants",
            "Top-rated elementary school",
            "Park across the street",
            "15-minute commute to tech district"
        ],
        recent_updates=[
            "Fully renovated kitchen (2023)",
            "Updated bathrooms with designer fixtures",
            "New roof and gutters (2022)",
            "Fresh exterior and interior paint"
        ],
        unique_selling_points=[
            "One of few original craftsman homes in area",
            "Oversized lot (0.25 acres)",
            "Original built-in cabinetry restored",
            "Energy-efficient windows throughout"
        ]
    )

    optimizer = ListingOptimizer(listing)

    print("=== LISTING MARKETING OPTIMIZATION ===\n")

    # Headlines
    print("COMPELLING HEADLINES:")
    headlines = optimizer.generate_headlines(5)
    for i, headline in enumerate(headlines, 1):
        print(f"{i}. {headline}")

    # Target buyers
    print("\n\nTARGET BUYER PERSONAS:")
    personas = optimizer.identify_target_buyers()
    for persona in personas:
        print(f"\n{persona['persona']}:")
        print(f"  Messaging Focus:")
        for msg in persona['messaging_focus']:
            print(f"    • {msg}")
        print(f"  Emotional Appeal: {persona['emotional_appeal']}")

    # Feature prioritization
    print("\n\nFEATURE PRIORITIZATION:")
    features = optimizer.prioritize_features()
    for feat in features[:8]:
        print(f"  {feat['feature']} (Score: {feat['importance_score']}/10 - {feat['category']})")

    # Short description
    print("\n\nLISTING DESCRIPTION (Medium Length):")
    description = optimizer.generate_listing_description(length="medium", tone="professional")
    print(description)

    # SEO Keywords
    print("\n\nSEO KEYWORDS:")
    keywords = optimizer.generate_seo_keywords()
    print(", ".join(keywords[:10]))


if __name__ == "__main__":
    main()
