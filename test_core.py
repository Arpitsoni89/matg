"""
Unit tests for Aura Definer core modules
"""

import unittest
from aura_definer import (
    Aura,
    AuraDefiner,
    AuraProfile,
    InvalidAttributeError,
    AuraProfileError,
)


class TestAura(unittest.TestCase):
    """Test Aura class"""

    def setUp(self):
        self.aura = Aura(
            "Test Aura",
            {"energy": 80, "creativity": 75, "communication": 60},
        )

    def test_aura_creation(self):
        """Test basic aura creation"""
        self.assertEqual(self.aura.name, "Test Aura")
        self.assertEqual(len(self.aura.attributes), 3)

    def test_set_attribute_valid(self):
        """Test setting valid attribute"""
        self.aura.set_attribute("focus", 85)
        self.assertEqual(self.aura.get_attribute("focus"), 85)

    def test_set_attribute_invalid(self):
        """Test invalid attribute intensity"""
        with self.assertRaises(InvalidAttributeError):
            self.aura.set_attribute("energy", 150)

        with self.assertRaises(InvalidAttributeError):
            self.aura.set_attribute("energy", -10)

    def test_get_dominant_attributes(self):
        """Test getting dominant attributes"""
        dominant = self.aura.get_dominant_attributes(2)
        self.assertEqual(len(dominant), 2)
        self.assertEqual(dominant[0][0], "energy")  # Highest

    def test_primary_color(self):
        """Test primary color assignment"""
        color = self.aura.get_primary_color()
        self.assertTrue(color.startswith("#"))
        self.assertEqual(len(color), 7)  # #RRGGBB

    def test_to_dict(self):
        """Test dictionary export"""
        aura_dict = self.aura.to_dict()
        self.assertIn("name", aura_dict)
        self.assertIn("attributes", aura_dict)
        self.assertIn("primary_color", aura_dict)


class TestAuraDefiner(unittest.TestCase):
    """Test AuraDefiner class"""

    def setUp(self):
        self.definer = AuraDefiner()
        self.aura1 = self.definer.create_aura(
            "Aura1", {"energy": 80, "creativity": 75}
        )
        self.aura2 = self.definer.create_aura(
            "Aura2", {"energy": 70, "creativity": 85}
        )

    def test_create_aura(self):
        """Test aura creation"""
        self.assertIsNotNone(self.aura1)
        self.assertEqual(self.aura1.name, "Aura1")

    def test_get_aura(self):
        """Test retrieving aura"""
        aura = self.definer.get_aura("Aura1")
        self.assertEqual(aura.name, "Aura1")

    def test_list_auras(self):
        """Test listing all auras"""
        auras = self.definer.list_auras()
        self.assertEqual(len(auras), 2)
        self.assertIn("Aura1", auras)

    def test_delete_aura(self):
        """Test deleting aura"""
        success = self.definer.delete_aura("Aura1")
        self.assertTrue(success)
        self.assertEqual(len(self.definer.list_auras()), 1)

    def test_compare_auras(self):
        """Test aura comparison"""
        comparison = self.definer.compare_auras("Aura1", "Aura2")
        self.assertIn("similarity_score", comparison)
        self.assertIn("differences", comparison)
        self.assertTrue(0 <= comparison["similarity_score"] <= 100)


class TestAuraProfile(unittest.TestCase):
    """Test AuraProfile class"""

    def setUp(self):
        self.profile = AuraProfile("Test Profile")

    def test_profile_creation(self):
        """Test profile creation"""
        self.assertEqual(self.profile.profile_name, "Test Profile")

    def test_add_aura_to_profile(self):
        """Test adding aura to profile"""
        self.profile.add_aura("Aura1", {"energy": 80, "creativity": 75})
        auras = self.profile.definer.list_auras()
        self.assertEqual(len(auras), 1)

    def test_metadata(self):
        """Test metadata operations"""
        self.profile.set_metadata("owner", "John Doe")
        self.assertEqual(self.profile.get_metadata("owner"), "John Doe")

    def test_analyze_empty_profile(self):
        """Test analyzing empty profile raises error"""
        with self.assertRaises(AuraProfileError):
            self.profile.analyze_profile()

    def test_analyze_profile(self):
        """Test profile analysis"""
        self.profile.add_aura("Aura1", {"energy": 80})
        self.profile.add_aura("Aura2", {"energy": 70})
        analysis = self.profile.analyze_profile()
        self.assertEqual(analysis["total_auras"], 2)
        self.assertEqual(len(analysis["auras"]), 2)


if __name__ == "__main__":
    unittest.main()
