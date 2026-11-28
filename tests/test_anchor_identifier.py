import unittest
from src.anchor_identifier import AnchorIdentifier, identify_anchors_in_text, Anchor

class TestAnchorIdentifier(unittest.TestCase):

    def setUp(self):
        self.identifier = AnchorIdentifier()

    def test_identify_anchors(self):
        # Test text with various anchor patterns
        text = "This wisdom reference includes Pentacle 5 and Psalm 23. It also mentions Genesis 1:1 and Proverbs 13."

        anchors = self.identifier.identify_anchors(text)

        # Should find at least some anchors
        self.assertGreater(len(anchors), 0)

        # Check that we found the expected anchor types
        anchor_types = [anchor.type for anchor in anchors]
        self.assertIn('pentacle', anchor_types)
        self.assertIn('psalm', anchor_types)
        self.assertIn('scripture', anchor_types)

    def test_validate_anchor(self):
        # Test validation of an approved anchor type
        anchor = Anchor(
            id="pentacle_5",
            name="Pentacle 5",
            type="pentacle",
            reference="Pentacle 5",
            is_approved=True,
            confidence_score=0.9
        )

        result = self.identifier.validate_anchor(anchor)
        self.assertTrue(result)

    def test_validate_unapproved_anchor(self):
        # Test validation of an unapproved anchor type
        anchor = Anchor(
            id="invalid_type_1",
            name="Invalid Type 1",
            type="invalid_type",
            reference="Invalid Type 1",
            is_approved=False,
            confidence_score=0.5
        )

        result = self.identifier.validate_anchor(anchor)
        self.assertFalse(result)

    def test_convenience_function(self):
        # Test the convenience function
        text = "Pentacle 3 and Psalm 46 are referenced here."
        anchors = identify_anchors_in_text(text)

        self.assertGreater(len(anchors), 0)
        anchor_types = [anchor.type for anchor in anchors]
        self.assertIn('pentacle', anchor_types)
        self.assertIn('psalm', anchor_types)

if __name__ == '__main__':
    unittest.main()