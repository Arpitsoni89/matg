"""
Aura Definer - Define and analyze auras with customizable attributes
"""

from .core import Aura, AuraDefiner, AuraProfile
from .colors import AuraColor, ColorMapping
from .exceptions import AuraDefinitionError, InvalidAttributeError

__version__ = "1.0.0"
__author__ = "Arpit Soni"
__email__ = "your.email@example.com"

__all__ = [
    "Aura",
    "AuraDefiner",
    "AuraProfile",
    "AuraColor",
    "ColorMapping",
    "AuraDefinitionError",
    "InvalidAttributeError",
]
