"""Algorithm types and their visualization rules"""

from enum import Enum
import numpy as np
from typing import Dict, List
from ..core.cube import Cube


class AlgorithmType(Enum):
    """Types of algorithms with different visualization rules"""
    OLL = "oll"         # Orient Last Layer
    PLL = "pll"         # Permute Last Layer
    ZBLL = "zbll"       # Zborowski-Bruchem Last Layer
    LAST_SLOT = "last_slot"  # Last F2L pair + LL
    CUSTOM = "custom"   # Custom visualization

    @classmethod
    def from_string(cls, type_str: str) -> 'AlgorithmType':
        """Create AlgorithmType from string"""
        type_map = {
            'oll': cls.OLL,
            'pll': cls.PLL,
            'zbll': cls.ZBLL,
            'last_slot': cls.LAST_SLOT,
            'custom': cls.CUSTOM,
        }
        return type_map.get(type_str.lower(), cls.OLL)


class VisualizationRules:
    """Defines what to show/grey for each algorithm type"""

    @staticmethod
    def get_grey_mask(algorithm_type: AlgorithmType, cube: Cube) -> Dict[str, np.ndarray]:
        """
        Return dictionary indicating which stickers to grey out

        Args:
            algorithm_type: Type of algorithm
            cube: Current cube state

        Returns:
            Dictionary of boolean masks for each face
            True = grey out this sticker
            False = show this sticker normally
        """
        # Initialize all faces as not greyed
        grey_mask = {
            face: np.full((3, 3), False, dtype=bool)
            for face in ['U', 'D', 'L', 'R', 'F', 'B']
        }

        if algorithm_type == AlgorithmType.OLL:
            # OLL: Grey out side face colors, show only U face
            # Also grey out the entire D face and lower parts of side faces
            grey_mask['D'] = np.full((3, 3), True, dtype=bool)
            grey_mask['L'][1:, :] = True
            grey_mask['R'][1:, :] = True
            grey_mask['F'][1:, :] = True
            grey_mask['B'][1:, :] = True

        elif algorithm_type == AlgorithmType.PLL:
            # PLL: Show U face and top row of sides, grey out rest
            # For PLL, we show the permutation state
            grey_mask['D'] = np.full((3, 3), True, dtype=bool)
            grey_mask['L'][1:, :] = True
            grey_mask['R'][1:, :] = True
            grey_mask['F'][1:, :] = True
            grey_mask['B'][1:, :] = True

        elif algorithm_type == AlgorithmType.ZBLL:
            # ZBLL: Show full last layer, grey out D and lower parts
            grey_mask['D'] = np.full((3, 3), True, dtype=bool)
            grey_mask['L'][1:, :] = True
            grey_mask['R'][1:, :] = True
            grey_mask['F'][1:, :] = True
            grey_mask['B'][1:, :] = True

        elif algorithm_type == AlgorithmType.LAST_SLOT:
            # Last Slot: Show last F2L pair + LL
            # For now, similar to ZBLL but we'll handle this in 3D renderer
            grey_mask['D'][1:, 1:] = True  # Grey center and most of D
            grey_mask['L'][1:, :] = True
            grey_mask['R'][1:, :] = True
            grey_mask['F'][1:, :] = True
            grey_mask['B'][1:, :] = True

        return grey_mask

    @staticmethod
    def get_display_faces(algorithm_type: AlgorithmType) -> List[str]:
        """
        Return which faces to display for each type

        Args:
            algorithm_type: Type of algorithm

        Returns:
            List of face names to display
        """
        if algorithm_type == AlgorithmType.OLL:
            return ['U']
        elif algorithm_type == AlgorithmType.PLL:
            return ['U', 'F', 'R', 'B', 'L']
        elif algorithm_type == AlgorithmType.ZBLL:
            return ['U', 'F', 'R', 'B', 'L']
        elif algorithm_type == AlgorithmType.LAST_SLOT:
            return ['U', 'F', 'R', 'B', 'L', 'D']
        else:
            return ['U', 'F', 'R', 'B', 'L']

    @staticmethod
    def should_grey_sticker(face: str, row: int, col: int,
                           algorithm_type: AlgorithmType,
                           color_id: int = None) -> bool:
        """
        Determine if a specific sticker should be greyed out

        Args:
            face: Face name ('U', 'D', 'L', 'R', 'F', 'B')
            row: Row index (0-2)
            col: Column index (0-2)
            algorithm_type: Type of algorithm
            color_id: Color ID of the sticker (0-5), used for OLL

        Returns:
            True if should be greyed, False otherwise
        """
        if algorithm_type == AlgorithmType.OLL:
            # OLL: Show white (0) stickers, grey all others
            # Only orientation matters, not which non-white colors
            if color_id is not None:
                return color_id != 0  # Grey if not white
            else:
                return False  # Default to not grey if color not provided

        elif algorithm_type == AlgorithmType.PLL:
            # PLL: Show U face and top row of sides
            if face == 'U':
                return False
            elif face in ['F', 'R', 'B', 'L'] and row == 0:
                return False
            else:
                return True

        elif algorithm_type == AlgorithmType.ZBLL:
            # ZBLL: Show U face and top row of sides
            if face == 'U':
                return False
            elif face in ['F', 'R', 'B', 'L'] and row == 0:
                return False
            else:
                return True

        elif algorithm_type == AlgorithmType.LAST_SLOT:
            # Last Slot: Show more pieces for F2L context
            # This is simplified; actual implementation depends on slot
            if face == 'U':
                return False
            elif face in ['F', 'R', 'B', 'L'] and row == 0:
                return False
            else:
                return True

        else:
            return False
