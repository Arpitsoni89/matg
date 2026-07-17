"""
Custom exceptions for Aura Definer package
"""


class AuraDefinitionError(Exception):
    """Raised when there's an error in aura definition"""
    pass


class InvalidAttributeError(AuraDefinitionError):
    """Raised when an invalid attribute is provided"""
    pass


class InvalidColorError(AuraDefinitionError):
    """Raised when an invalid color value is provided"""
    pass


class AuraProfileError(AuraDefinitionError):
    """Raised when there's an error with aura profile operations"""
    pass
