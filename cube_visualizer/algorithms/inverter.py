"""Algorithm inversion logic"""

from typing import List
from ..core.cube import Cube
from ..core.notation import NotationParser


class AlgorithmInverter:
    """Inverts algorithms to find the scrambled state"""

    @staticmethod
    def invert_move(move: str) -> str:
        """
        Invert a single move

        Args:
            move: Single move in Singmaster notation

        Returns:
            Inverted move

        Examples:
            >>> AlgorithmInverter.invert_move('R')
            "R'"
            >>> AlgorithmInverter.invert_move("R'")
            'R'
            >>> AlgorithmInverter.invert_move('R2')
            'R2'
            >>> AlgorithmInverter.invert_move('Rw')
            "Rw'"
        """
        if not move:
            return move

        # R2 is self-inverse
        if move.endswith('2'):
            return move

        # R' -> R
        if move.endswith("'"):
            return move[:-1]

        # R -> R'
        return move + "'"

    @staticmethod
    def invert_algorithm(algorithm: str) -> str:
        """
        Invert an entire algorithm

        Args:
            algorithm: Algorithm string in Singmaster notation

        Returns:
            Inverted algorithm

        Examples:
            >>> AlgorithmInverter.invert_algorithm("R U R' U'")
            "U R U' R'"
        """
        # Parse into individual moves
        moves = NotationParser.parse(algorithm)

        # Reverse order and invert each move
        inverted_moves = [AlgorithmInverter.invert_move(move) for move in reversed(moves)]

        # Join back into string
        return ' '.join(inverted_moves)

    @staticmethod
    def get_scrambled_state(algorithm: str, algorithm_type: str = 'oll') -> Cube:
        """
        Get the scrambled cube state that the algorithm solves

        Args:
            algorithm: Solving algorithm in Singmaster notation
            algorithm_type: Type of algorithm ('oll', 'pll', 'zbll', 'last_slot')

        Returns:
            Cube in scrambled state (before applying the algorithm)

        Process:
        1. Create solved cube
        2. Invert the algorithm
        3. Apply inverted algorithm to get scrambled state
        """
        # Create a solved cube
        cube = Cube()

        # Invert the algorithm
        inverted = AlgorithmInverter.invert_algorithm(algorithm)

        # Apply the inverted algorithm
        cube.apply_algorithm(inverted)

        return cube
