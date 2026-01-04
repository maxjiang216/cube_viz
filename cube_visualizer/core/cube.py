"""Cube state representation and manipulation"""

import numpy as np
from typing import Dict
import copy


class Cube:
    """
    Represents a 3x3x3 Rubik's Cube state using numpy arrays.

    State representation:
    - 6 faces (U, D, L, R, F, B)
    - Each face is a 3x3 numpy array
    - Values represent colors (0-5 for W, Y, O, R, G, B)

    Color encoding:
    0 = White (U face)
    1 = Yellow (D face)
    2 = Orange (L face)
    3 = Red (R face)
    4 = Green (F face)
    5 = Blue (B face)
    """

    # Color names for debugging
    COLOR_NAMES = {
        0: 'White',
        1: 'Yellow',
        2: 'Orange',
        3: 'Red',
        4: 'Green',
        5: 'Blue'
    }

    def __init__(self):
        """Initialize cube in solved state"""
        self.faces = {
            'U': np.full((3, 3), 0, dtype=np.int8),  # White (top)
            'D': np.full((3, 3), 1, dtype=np.int8),  # Yellow (bottom)
            'L': np.full((3, 3), 2, dtype=np.int8),  # Orange (left)
            'R': np.full((3, 3), 3, dtype=np.int8),  # Red (right)
            'F': np.full((3, 3), 4, dtype=np.int8),  # Green (front)
            'B': np.full((3, 3), 5, dtype=np.int8),  # Blue (back)
        }

    def copy(self) -> 'Cube':
        """Create a deep copy of the cube state"""
        new_cube = Cube()
        for face in self.faces:
            new_cube.faces[face] = self.faces[face].copy()
        return new_cube

    def reset(self) -> None:
        """Reset cube to solved state"""
        self.faces['U'] = np.full((3, 3), 0, dtype=np.int8)
        self.faces['D'] = np.full((3, 3), 1, dtype=np.int8)
        self.faces['L'] = np.full((3, 3), 2, dtype=np.int8)
        self.faces['R'] = np.full((3, 3), 3, dtype=np.int8)
        self.faces['F'] = np.full((3, 3), 4, dtype=np.int8)
        self.faces['B'] = np.full((3, 3), 5, dtype=np.int8)

    def apply_move(self, move: str) -> None:
        """
        Apply a single move to the cube

        Args:
            move: Move in Singmaster notation (e.g., 'R', "R'", 'R2')
        """
        from .moves import MoveExecutor
        MoveExecutor.execute_move(self, move)

    def apply_algorithm(self, algorithm: str) -> None:
        """
        Apply a sequence of moves (algorithm)

        Args:
            algorithm: Algorithm string in Singmaster notation
        """
        from .notation import NotationParser
        from .moves import MoveExecutor

        moves = NotationParser.parse(algorithm)
        for move in moves:
            MoveExecutor.execute_move(self, move)

    def get_last_layer(self, force_white_top: bool = False) -> Dict[str, np.ndarray]:
        """
        Extract last layer state (U face + top row of side faces)

        Args:
            force_white_top: If True, force all U face stickers to white (for PLL visualization)

        Returns:
            Dictionary with 'U', 'F', 'R', 'B', 'L' keys
            - 'U': full 3x3 array
            - Side faces: top row only (1x3 arrays)

        Note: B and R faces are reversed to match top-down view orientation
        """
        u_face = self.faces['U'].copy()

        # For PLL, force all U face stickers to white
        if force_white_top:
            u_face = np.full((3, 3), 0, dtype=np.int8)

        return {
            'U': u_face,
            'F': self.faces['F'][0, :].copy(),  # Top row, left to right
            'R': self.faces['R'][0, ::-1].copy(),  # Top row, reversed (front to back)
            'B': self.faces['B'][0, ::-1].copy(),  # Top row, reversed (right to left from above)
            'L': self.faces['L'][0, :].copy(),  # Top row, back to front
        }

    def get_f2l_pair(self, slot: int) -> Dict:
        """
        Extract F2L pair for a specific slot (0-3)

        Slots:
        0 = FR (Front-Right)
        1 = FL (Front-Left)
        2 = BL (Back-Left)
        3 = BR (Back-Right)

        Returns:
            Dictionary with corner and edge positions
        """
        # Slot positions (corner and edge piece locations)
        slots = {
            0: {  # FR
                'corner': [('F', 2, 2), ('R', 2, 0), ('D', 0, 2)],
                'edge': [('F', 1, 2), ('R', 1, 0)]
            },
            1: {  # FL
                'corner': [('F', 2, 0), ('L', 2, 2), ('D', 0, 0)],
                'edge': [('F', 1, 0), ('L', 1, 2)]
            },
            2: {  # BL
                'corner': [('B', 2, 2), ('L', 2, 0), ('D', 2, 0)],
                'edge': [('B', 1, 2), ('L', 1, 0)]
            },
            3: {  # BR
                'corner': [('B', 2, 0), ('R', 2, 2), ('D', 2, 2)],
                'edge': [('B', 1, 0), ('R', 1, 2)]
            },
        }

        slot_data = slots[slot]
        result = {
            'corner': [(face, row, col, self.faces[face][row, col])
                      for face, row, col in slot_data['corner']],
            'edge': [(face, row, col, self.faces[face][row, col])
                    for face, row, col in slot_data['edge']]
        }
        return result

    def __str__(self) -> str:
        """String representation for debugging"""
        result = []
        result.append("Cube state:")
        for face_name in ['U', 'L', 'F', 'R', 'B', 'D']:
            result.append(f"\n{face_name} face:")
            result.append(str(self.faces[face_name]))
        return '\n'.join(result)

    def __eq__(self, other: 'Cube') -> bool:
        """Check if two cubes have the same state"""
        if not isinstance(other, Cube):
            return False
        for face in self.faces:
            if not np.array_equal(self.faces[face], other.faces[face]):
                return False
        return True
