"""
Example usage of the Aura Definer package
"""

from aura_definer import (
    Aura,
    AuraDefiner,
    AuraProfile,
    ColorMapping,
    AuraColor,
)


def example_1_basic_aura():
    """Example 1: Create and analyze a basic aura"""
    print("=" * 60)
    print("Example 1: Basic Aura Creation")
    print("=" * 60)

    aura = Aura(
        name="Creative Professional",
        attributes={
            "creativity": 90,
            "energy": 78,
            "communication": 82,
            "focus": 75,
        },
    )

    print(f"Aura Name: {aura.name}")
    print(f"Attributes: {aura.attributes}")
    print(f"Dominant Traits: {aura.get_dominant_attributes(3)}")
    print(f"Primary Color: {aura.get_primary_color()}")
    print(f"Export: {aura.to_dict()}")
    print()


def example_2_multiple_auras():
    """Example 2: Create and compare multiple auras"""
    print("=" * 60)
    print("Example 2: Multiple Auras & Comparison")
    print("=" * 60)

    definer = AuraDefiner()

    # Create various auras
    aura1 = definer.create_aura(
        "Morning Energy",
        {
            "energy": 85,
            "focus": 90,
            "creativity": 80,
            "communication": 70,
        },
    )

    aura2 = definer.create_aura(
        "Afternoon Slump",
        {
            "energy": 45,
            "focus": 55,
            "creativity": 40,
            "communication": 60,
        },
    )

    aura3 = definer.create_aura(
        "Evening Chill",
        {
            "relaxation": 90,
            "intuition": 85,
            "spirituality": 88,
            "communication": 50,
        },
    )

    print(f"Created {len(definer.list_auras())} auras:")
    for name in definer.list_auras():
        print(f"  - {name}")

    # Compare two auras
    comparison = definer.compare_auras("Morning Energy", "Afternoon Slump")
    print(f"\nComparison (Morning vs Afternoon):")
    print(f"  Similarity Score: {comparison['similarity_score']:.1f}%")
    print(f"  Differences: {comparison['differences']}")
    print()


def example_3_custom_colors():
    """Example 3: Custom color mapping"""
    print("=" * 60)
    print("Example 3: Custom Color Mapping")
    print("=" * 60)

    # Create custom color scheme
    custom_colors = {
        "focus": "#0066FF",  # Custom blue
        "relaxation": "#00CC00",  # Custom green
        "creativity": "#FF6600",  # Custom orange
        "spirituality": "#9900CC",  # Custom purple
    }

    color_mapping = ColorMapping(custom_colors)
    definer = AuraDefiner(color_mapping)

    aura = definer.create_aura(
        "Balanced State",
        {
            "focus": 75,
            "relaxation": 70,
            "creativity": 80,
            "spirituality": 85,
        },
    )

    print("Custom Color Mapping:")
    print(color_mapping.to_dict())
    print(f"\nAura '{aura.name}' Primary Color: {aura.get_primary_color()}")
    print()


def example_4_aura_profiles():
    """Example 4: Create and analyze complete aura profiles"""
    print("=" * 60)
    print("Example 4: Aura Profiles")
    print("=" * 60)

    profile = AuraProfile("Daily Energy Patterns")

    # Add multiple auras representing different times
    profile.add_aura(
        "Morning (6-9 AM)",
        {
            "energy": 75,
            "focus": 85,
            "communication": 70,
            "creativity": 80,
        },
    )

    profile.add_aura(
        "Midday (12-2 PM)",
        {
            "energy": 65,
            "focus": 70,
            "communication": 85,
            "creativity": 60,
        },
    )

    profile.add_aura(
        "Evening (6-9 PM)",
        {
            "energy": 50,
            "focus": 45,
            "relaxation": 80,
            "creativity": 55,
        },
    )

    # Add metadata
    profile.set_metadata("owner", "John Developer")
    profile.set_metadata("purpose", "Track energy patterns")
    profile.set_metadata("tracking_period", "1 week")

    # Analyze the profile
    analysis = profile.analyze_profile()
    print(f"Profile: {analysis['profile_name']}")
    print(f"Total Auras: {analysis['total_auras']}")
    print(f"Aura Names: {', '.join(analysis['aura_names'])}")
    print(f"Metadata: {analysis['metadata']}")
    print()


def example_5_json_export():
    """Example 5: Export to JSON"""
    print("=" * 60)
    print("Example 5: JSON Export")
    print("=" * 60)

    import json

    definer = AuraDefiner()
    aura = definer.create_aura(
        "JSON Export Example",
        {"energy": 80, "creativity": 75, "focus": 70},
    )

    # Export single aura
    aura_json = json.dumps(aura.to_dict(), indent=2)
    print("Single Aura Export:")
    print(aura_json)
    print()


def example_6_attribute_modification():
    """Example 6: Modify aura attributes"""
    print("=" * 60)
    print("Example 6: Attribute Modification")
    print("=" * 60)

    aura = Aura(
        "Growth Journey",
        {"confidence": 50, "skill": 40, "experience": 30},
    )

    print(f"Initial state: {aura.to_dict()['attributes']}")

    # Update attributes over time (simulating growth)
    aura.set_attribute("confidence", 65)
    aura.set_attribute("skill", 70)
    aura.set_attribute("experience", 50)

    print(f"After growth: {aura.to_dict()['attributes']}")
    print(f"Dominant traits: {aura.get_dominant_attributes()}")
    print()


def run_all_examples():
    """Run all examples"""
    print("\n")
    print("█" * 60)
    print("█" + " " * 58 + "█")
    print("█" + "  AURA DEFINER - USAGE EXAMPLES".center(58) + "█")
    print("█" + " " * 58 + "█")
    print("█" * 60)
    print("\n")

    example_1_basic_aura()
    example_2_multiple_auras()
    example_3_custom_colors()
    example_4_aura_profiles()
    example_5_json_export()
    example_6_attribute_modification()

    print("=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    run_all_examples()
