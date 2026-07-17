"""
Core Aura Definer classes
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
from .colors import ColorMapping
from .exceptions import InvalidAttributeError, AuraProfileError


class Aura:
    """Represents an individual aura with attributes and intensity"""

    def __init__(
        self,
        name: str,
        attributes: Dict[str, float],
        color_mapping: Optional[ColorMapping] = None,
    ):
        """
        Initialize an Aura

        Args:
            name (str): Name of the aura
            attributes (dict): Dictionary of attribute names and intensity values (0-100)
            color_mapping (ColorMapping): Optional custom color mapping
        """
        self.name = name
        self.attributes = {}
        self.color_mapping = color_mapping or ColorMapping()
        self.created_at = datetime.now()

        for attr, intensity in attributes.items():
            self.set_attribute(attr, intensity)

    def set_attribute(self, attribute: str, intensity: float):
        """
        Set an attribute and its intensity

        Args:
            attribute (str): Attribute name
            intensity (float): Intensity value (0-100)

        Raises:
            InvalidAttributeError: If intensity is out of range
        """
        if not 0 <= intensity <= 100:
            raise InvalidAttributeError(
                f"Intensity must be between 0 and 100, got {intensity}"
            )
        self.attributes[attribute] = intensity

    def get_attribute(self, attribute: str) -> Optional[float]:
        """Get intensity of an attribute"""
        return self.attributes.get(attribute)

    def get_dominant_attributes(self, top_n: int = 3) -> List[tuple]:
        """
        Get the most dominant attributes

        Args:
            top_n (int): Number of top attributes to return

        Returns:
            list: List of tuples (attribute, intensity) sorted by intensity
        """
        sorted_attrs = sorted(
            self.attributes.items(), key=lambda x: x[1], reverse=True
        )
        return sorted_attrs[:top_n]

    def get_primary_color(self) -> str:
        """Get color of the most dominant attribute"""
        if not self.attributes:
            return "#FFFFFF"
        dominant_attr = max(self.attributes.items(), key=lambda x: x[1])
        return self.color_mapping.get_color(dominant_attr[0])

    def to_dict(self) -> Dict[str, Any]:
        """Convert aura to dictionary representation"""
        return {
            "name": self.name,
            "attributes": self.attributes.copy(),
            "primary_color": self.get_primary_color(),
            "dominant_attributes": dict(self.get_dominant_attributes()),
            "created_at": self.created_at.isoformat(),
        }

    def __repr__(self):
        return f"Aura(name='{self.name}', attributes={len(self.attributes)})"

    def __str__(self):
        attrs_str = ", ".join(
            f"{k}: {v}" for k, v in self.get_dominant_attributes()
        )
        return f"Aura '{self.name}' - {attrs_str}"


class AuraDefiner:
    """Defines and manages multiple auras"""

    def __init__(self, color_mapping: Optional[ColorMapping] = None):
        """
        Initialize AuraDefiner

        Args:
            color_mapping (ColorMapping): Optional custom color mapping
        """
        self.auras: Dict[str, Aura] = {}
        self.color_mapping = color_mapping or ColorMapping()

    def create_aura(self, name: str, attributes: Dict[str, float]) -> Aura:
        """
        Create a new aura

        Args:
            name (str): Aura name
            attributes (dict): Attribute-intensity pairs

        Returns:
            Aura: The created aura object
        """
        aura = Aura(name, attributes, self.color_mapping)
        self.auras[name] = aura
        return aura

    def get_aura(self, name: str) -> Optional[Aura]:
        """Get an aura by name"""
        return self.auras.get(name)

    def delete_aura(self, name: str) -> bool:
        """Delete an aura by name"""
        if name in self.auras:
            del self.auras[name]
            return True
        return False

    def list_auras(self) -> List[str]:
        """Get all aura names"""
        return list(self.auras.keys())

    def compare_auras(self, aura1_name: str, aura2_name: str) -> Dict[str, Any]:
        """
        Compare two auras

        Args:
            aura1_name (str): Name of first aura
            aura2_name (str): Name of second aura

        Returns:
            dict: Comparison results

        Raises:
            AuraProfileError: If auras don't exist
        """
        aura1 = self.get_aura(aura1_name)
        aura2 = self.get_aura(aura2_name)

        if not aura1 or not aura2:
            raise AuraProfileError("One or both auras not found")

        common_attrs = set(aura1.attributes.keys()) & set(aura2.attributes.keys())
        differences = {}

        for attr in common_attrs:
            diff = abs(aura1.attributes[attr] - aura2.attributes[attr])
            differences[attr] = {
                "aura1": aura1.attributes[attr],
                "aura2": aura2.attributes[attr],
                "difference": diff,
            }

        return {
            "aura1": aura1_name,
            "aura2": aura2_name,
            "common_attributes": list(common_attrs),
            "differences": differences,
            "similarity_score": self._calculate_similarity(differences),
        }

    @staticmethod
    def _calculate_similarity(differences: Dict) -> float:
        """Calculate similarity score between 0-100"""
        if not differences:
            return 100.0
        avg_diff = sum(d["difference"] for d in differences.values()) / len(
            differences
        )
        return max(0, 100 - avg_diff)

    def __repr__(self):
        return f"AuraDefiner(auras={len(self.auras)})"


class AuraProfile:
    """Create and manage complete aura profiles"""

    def __init__(self, profile_name: str):
        """
        Initialize AuraProfile

        Args:
            profile_name (str): Name of the profile
        """
        self.profile_name = profile_name
        self.definer = AuraDefiner()
        self.metadata: Dict[str, Any] = {}
        self.created_at = datetime.now()

    def add_aura(self, name: str, attributes: Dict[str, float]) -> Aura:
        """Add an aura to the profile"""
        return self.definer.create_aura(name, attributes)

    def set_metadata(self, key: str, value: Any):
        """Set profile metadata"""
        self.metadata[key] = value

    def get_metadata(self, key: str) -> Optional[Any]:
        """Get profile metadata"""
        return self.metadata.get(key)

    def analyze_profile(self) -> Dict[str, Any]:
        """Get comprehensive profile analysis"""
        aura_list = self.definer.list_auras()
        if not aura_list:
            raise AuraProfileError("No auras in profile")

        auras_data = [self.definer.get_aura(name).to_dict() for name in aura_list]

        return {
            "profile_name": self.profile_name,
            "total_auras": len(aura_list),
            "auras": auras_data,
            "metadata": self.metadata.copy(),
            "created_at": self.created_at.isoformat(),
            "aura_names": aura_list,
        }

    def export_profile(self) -> Dict[str, Any]:
        """Export profile as dictionary"""
        return self.analyze_profile()

    def __repr__(self):
        return f"AuraProfile(name='{self.profile_name}', auras={len(self.definer.list_auras())})"
