"""Singmaster notation parser"""

import re
from typing import List


class NotationParser:
    """Parse Singmaster notation strings into individual moves"""

    # Regex patterns for different move types
    MOVE_PATTERN = r"([UDLRFBMES]|[UDLRFB]w|[xyz])([2']?)"

    @staticmethod
    def parse(algorithm: str) -> List[str]:
        """
        Parse algorithm string into list of individual moves

        Args:
            algorithm: String in Singmaster notation

        Returns:
            List of individual moves

        Examples:
            >>> NotationParser.parse("R U R' U'")
            ['R', 'U', "R'", "U'"]
            >>> NotationParser.parse("R2 U2 R2")
            ['R2', 'U2', 'R2']
            >>> NotationParser.parse("Rw U M'")
            ['Rw', 'U', "M'"]
        """
        # Normalize: remove extra whitespace
        algorithm = ' '.join(algorithm.split())

        # Find all moves using regex
        matches = re.findall(NotationParser.MOVE_PATTERN, algorithm)

        # Combine base move and modifier
        moves = []
        for base, modifier in matches:
            move = base + modifier
            moves.append(move)

        return moves

    @staticmethod
    def validate_move(move: str) -> bool:
        """
        Validate if a move is legal Singmaster notation

        Args:
            move: Single move string

        Returns:
            True if valid, False otherwise
        """
        if not move:
            return False

        pattern = re.compile(r'^([UDLRFBMES]|[UDLRFB]w|[xyz])([2\']?)$')
        return bool(pattern.match(move))

    @staticmethod
    def normalize(algorithm: str) -> str:
        """
        Normalize spacing and formatting

        Args:
            algorithm: Algorithm string

        Returns:
            Normalized algorithm string
        """
        moves = NotationParser.parse(algorithm)
        return ' '.join(moves)

    @staticmethod
    def validate_algorithm(algorithm: str) -> bool:
        """
        Validate if an entire algorithm is valid

        Args:
            algorithm: Algorithm string

        Returns:
            True if all moves are valid, False otherwise
        """
        try:
            moves = NotationParser.parse(algorithm)
            return all(NotationParser.validate_move(move) for move in moves)
        except Exception:
            return False
