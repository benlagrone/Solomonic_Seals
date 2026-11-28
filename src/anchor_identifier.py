"""
Anchor Identifier Module

This module provides core logic to identify and validate approved anchors
for wisdom references in the Solomonic Clock system.
"""

import re
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass


@dataclass
class Anchor:
    """Represents an identified anchor with its properties."""
    id: str
    name: str
    type: str
    reference: str
    is_approved: bool
    confidence_score: float


class AnchorIdentifier:
    """Core logic to identify and validate approved anchors for wisdom references."""

    def __init__(self):
        # Approved anchor types for wisdom references
        self.approved_anchor_types = {
            'pentacle', 'psalm', 'scripture', 'hierachy',
            'clock_relevance', 'life_domain', 'passage_meaning'
        }

        # Regular expressions for different anchor patterns
        self.anchor_patterns = {
            'pentacle': r'Pentacle\s+(\d+)',
            'psalm': r'Psalm\s+(\d+)',
            'scripture': r'(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1\s+Samuel|2\s+Samuel|1\s+Kings|2\s+Kings|1\s+Chronicles|2\s+Chronicles|Ezra|Nehemiah|Esther|Job|Psalms|Proverbs|Ecclesiastes|Song\s+of\s+Solomon|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|1\s+Corinthians|2\s+Corinthians|Galatians|Ephesians|Philippians|Colossians|1\s+Thessalonians|2\s+Thessalonians|1\s+Timothy|2\s+Timothy|Titus|Philemon|Hebrews|James|1\s+Peter|2\s+Peter|1\s+John|2\s+John|3\s+John|Jude|Revelation)\s+(\d+):(\d+)',
            'hierachy': r'Hierachy\s+(\w+)',
            'clock_relevance': r'Clock\s+Relevance\s+(\w+)',
            'life_domain': r'Life\s+Domain\s+(\w+)',
            'passage_meaning': r'Passage\s+Meaning\s+(\w+)'
        }

    def identify_anchors(self, text: str) -> List[Anchor]:
        """
        Identify potential anchors in the given text.

        Args:
            text (str): The text to search for anchors

        Returns:
            List[Anchor]: List of identified anchors
        """
        anchors = []

        # Search for each anchor type pattern
        for anchor_type, pattern in self.anchor_patterns.items():
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                anchor_id = f"{anchor_type}_{match.group(0).replace(' ', '_')}"
                anchor = Anchor(
                    id=anchor_id,
                    name=match.group(0),
                    type=anchor_type,
                    reference=match.group(0),
                    is_approved=self._is_anchor_approved(anchor_type),
                    confidence_score=self._calculate_confidence(anchor_type, match)
                )
                anchors.append(anchor)

        return anchors

    def validate_anchor(self, anchor: Anchor) -> bool:
        """
        Validate if an anchor is approved for wisdom references.

        Args:
            anchor (Anchor): The anchor to validate

        Returns:
            bool: True if anchor is approved, False otherwise
        """
        return self._is_anchor_approved(anchor.type)

    def _is_anchor_approved(self, anchor_type: str) -> bool:
        """
        Check if an anchor type is approved for wisdom references.

        Args:
            anchor_type (str): The type of anchor to check

        Returns:
            bool: True if approved, False otherwise
        """
        return anchor_type in self.approved_anchor_types

    def _calculate_confidence(self, anchor_type: str, match) -> float:
        """
        Calculate confidence score for an identified anchor.

        Args:
            anchor_type (str): The type of anchor
            match: The regex match object

        Returns:
            float: Confidence score between 0 and 1
        """
        # Base confidence is high for known patterns
        base_confidence = 0.8

        # Adjust based on anchor type specificity
        if anchor_type == 'scripture':
            # Scripture references are very specific, so higher confidence
            return min(1.0, base_confidence + 0.15)
        elif anchor_type in ['pentacle', 'psalm']:
            # These are also quite specific
            return min(1.0, base_confidence + 0.1)
        else:
            # General anchors
            return base_confidence


def identify_anchors_in_text(text: str) -> List[Anchor]:
    """
    Convenience function to identify anchors in text.

    Args:
        text (str): The text to search for anchors

    Returns:
        List[Anchor]: List of identified anchors
    """
    identifier = AnchorIdentifier()
    return identifier.identify_anchors(text)


def validate_anchor(anchor: Anchor) -> bool:
    """
    Convenience function to validate an anchor.

    Args:
        anchor (Anchor): The anchor to validate

    Returns:
        bool: True if anchor is approved, False otherwise
    """
    identifier = AnchorIdentifier()
    return identifier.validate_anchor(anchor)