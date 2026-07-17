"""
Color utilities for Aura Definer
"""

import re
from enum import Enum
from .exceptions import InvalidColorError


class AuraColor(Enum):
    """Predefined aura colors with their associated meanings"""
    RED = "#FF0000"
    ORANGE = "#FFA500"
    YELLOW = "#FFFF00"
    GREEN = "#00FF00"
    BLUE = "#0000FF"
    INDIGO = "#4B0082"
    VIOLET = "#9400D3"
    PINK = "#FFC0CB"
    SILVER = "#C0C0C0"
    GOLD = "#FFD700"
    WHITE = "#FFFFFF"
    BLACK = "#000000"


class ColorMapping:
    """Maps attributes to colors"""

    DEFAULT_MAPPING = {
        "energy": AuraColor.RED,
        "creativity": AuraColor.ORANGE,
        "joy": AuraColor.YELLOW,
        "growth": AuraColor.GREEN,
        "communication": AuraColor.BLUE,
        "intuition": AuraColor.INDIGO,
        "spirituality": AuraColor.VIOLET,
        "love": AuraColor.PINK,
        "clarity": AuraColor.SILVER,
        "prosperity": AuraColor.GOLD,
        "purity": AuraColor.WHITE,
    }

    def __init__(self, custom_mapping=None):
        """
        Initialize ColorMapping with optional custom mapping

        Args:
            custom_mapping (dict): Optional custom attribute-to-color mapping
        """
        self.mapping = self.DEFAULT_MAPPING.copy()
        if custom_mapping:
            self.mapping.update(custom_mapping)

    def get_color(self, attribute: str) -> str:
        """
        Get color hex value for an attribute

        Args:
            attribute (str): Attribute name

        Returns:
            str: Hex color code

        Raises:
            InvalidColorError: If attribute has no color mapping
        """
        if attribute not in self.mapping:
            raise InvalidColorError(
                f"No color mapping found for attribute '{attribute}'"
            )
        color = self.mapping[attribute]
        if isinstance(color, AuraColor):
            return color.value
        return self._validate_hex_color(color)

    def set_color(self, attribute: str, color):
        """
        Set color for an attribute

        Args:
            attribute (str): Attribute name
            color: AuraColor enum or hex string

        Raises:
            InvalidColorError: If color format is invalid
        """
        if isinstance(color, AuraColor):
            self.mapping[attribute] = color
        elif isinstance(color, str):
            self._validate_hex_color(color)
            self.mapping[attribute] = color
        else:
            raise InvalidColorError(
                f"Color must be AuraColor enum or hex string, got {type(color)}"
            )

    @staticmethod
    def _validate_hex_color(color: str) -> str:
        """
        Validate hex color format

        Args:
            color (str): Hex color code

        Returns:
            str: Validated hex color code

        Raises:
            InvalidColorError: If hex format is invalid
        """
        if not re.match(r"^#[0-9A-Fa-f]{6}$", color):
            raise InvalidColorError(
                f"Invalid hex color format: '{color}'. Expected format: #RRGGBB"
            )
        return color

    def to_dict(self):
        """Convert mapping to dictionary"""
        return {
            attr: (color.value if isinstance(color, AuraColor) else color)
            for attr, color in self.mapping.items()
        }
