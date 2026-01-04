"""3D isometric view renderer using matplotlib"""

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
from typing import Tuple, List
from ..core.cube import Cube
from ..algorithms.algorithm_types import AlgorithmType
from .colors import ColorScheme


class Renderer3D:
    """Renders 3D isometric view for last slot algorithms"""

    def __init__(self,
                 color_scheme: ColorScheme = None,
                 view_angle: Tuple[int, int] = (30, 45)):
        """
        Initialize with viewing angle

        Args:
            color_scheme: Color scheme to use
            view_angle: Tuple of (elevation, azimuth) in degrees
        """
        self.color_scheme = color_scheme if color_scheme else ColorScheme()
        self.elevation, self.azimuth = view_angle

    def render_cube_3d(self,
                      cube: Cube,
                      algorithm_type: AlgorithmType,
                      output_path: str,
                      slot: int = 0) -> None:
        """
        Render 3D isometric view

        Args:
            cube: Cube state to render
            algorithm_type: Type of algorithm
            output_path: Path to save PNG file
            slot: F2L slot to highlight (0-3), only used for LAST_SLOT type
        """
        fig = plt.figure(figsize=(8, 8))
        ax = fig.add_subplot(111, projection='3d')

        # Draw each visible face
        self._draw_face_3d(ax, cube, 'U', algorithm_type)
        self._draw_face_3d(ax, cube, 'F', algorithm_type)
        self._draw_face_3d(ax, cube, 'R', algorithm_type)

        # Set viewing angle
        ax.view_init(elev=self.elevation, azim=self.azimuth)

        # Set equal aspect ratio and remove axes
        ax.set_xlim(0, 3)
        ax.set_ylim(0, 3)
        ax.set_zlim(0, 3)
        ax.set_box_aspect([1, 1, 1])
        ax.axis('off')

        # Save
        plt.tight_layout()
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()

    def _draw_face_3d(self,
                     ax: Axes3D,
                     cube: Cube,
                     face: str,
                     algorithm_type: AlgorithmType) -> None:
        """
        Draw a single face in 3D space

        Args:
            ax: 3D axes object
            cube: Cube state
            face: Face name ('U', 'D', 'L', 'R', 'F', 'B')
            algorithm_type: Algorithm type for greying rules
        """
        face_data = cube.faces[face]

        # Define face positions in 3D space
        # Cube is from 0 to 3 in each dimension
        # Each sticker is 1x1

        for row in range(3):
            for col in range(3):
                color_id = face_data[row, col]

                # Determine if should be greyed
                from ..algorithms.algorithm_types import VisualizationRules
                greyed = VisualizationRules.should_grey_sticker(face, row, col, algorithm_type, color_id)

                # Get color
                color_rgb = self.color_scheme.get_color(color_id, greyed)
                color_normalized = tuple(c / 255.0 for c in color_rgb)

                # Get vertices for this sticker
                vertices = self._get_sticker_vertices(face, row, col)

                # Create polygon
                poly = [[vertices[0], vertices[1], vertices[2], vertices[3]]]
                collection = Poly3DCollection(poly, facecolors=[color_normalized],
                                            edgecolors='black', linewidths=2)
                ax.add_collection3d(collection)

    def _get_sticker_vertices(self, face: str, row: int, col: int) -> List[Tuple[float, float, float]]:
        """
        Get 3D coordinates of the four corners of a sticker

        Args:
            face: Face name
            row: Row index (0-2)
            col: Column index (0-2)

        Returns:
            List of 4 vertices [(x, y, z), ...]
        """
        # Sticker corners in 3D space
        # Cube from 0 to 3, each sticker is 1x1

        if face == 'U':
            # Top face (z = 3)
            # Row 0 is at back (y = 3), row 2 is at front (y = 0)
            # Col 0 is at left (x = 0), col 2 is at right (x = 3)
            x0, x1 = col, col + 1
            y0, y1 = 2 - row, 3 - row
            z = 3
            return [
                (x0, y1, z), (x1, y1, z),
                (x1, y0, z), (x0, y0, z)
            ]

        elif face == 'D':
            # Bottom face (z = 0)
            x0, x1 = col, col + 1
            y0, y1 = row, row + 1
            z = 0
            return [
                (x0, y0, z), (x1, y0, z),
                (x1, y1, z), (x0, y1, z)
            ]

        elif face == 'F':
            # Front face (y = 0)
            # Row 0 is at top (z = 3), row 2 is at bottom (z = 0)
            x0, x1 = col, col + 1
            z0, z1 = 2 - row, 3 - row
            y = 0
            return [
                (x0, y, z0), (x1, y, z0),
                (x1, y, z1), (x0, y, z1)
            ]

        elif face == 'B':
            # Back face (y = 3)
            x0, x1 = 2 - col, 3 - col  # Reversed for back face
            z0, z1 = 2 - row, 3 - row
            y = 3
            return [
                (x0, y, z1), (x1, y, z1),
                (x1, y, z0), (x0, y, z0)
            ]

        elif face == 'L':
            # Left face (x = 0)
            y0, y1 = 2 - col, 3 - col
            z0, z1 = 2 - row, 3 - row
            x = 0
            return [
                (x, y1, z1), (x, y0, z1),
                (x, y0, z0), (x, y1, z0)
            ]

        elif face == 'R':
            # Right face (x = 3)
            y0, y1 = col, col + 1
            z0, z1 = 2 - row, 3 - row
            x = 3
            return [
                (x, y0, z1), (x, y1, z1),
                (x, y1, z0), (x, y0, z0)
            ]

        return []

    def render_algorithm_case_3d(self,
                                algorithm: str,
                                algorithm_type: AlgorithmType,
                                output_path: str,
                                slot: int = 0) -> None:
        """
        Convenience method: render the case for a given algorithm in 3D

        Args:
            algorithm: Algorithm in Singmaster notation
            algorithm_type: Type of algorithm
            output_path: Path to save PNG file
            slot: F2L slot (0-3)
        """
        from ..algorithms.inverter import AlgorithmInverter

        # Get scrambled state
        cube = AlgorithmInverter.get_scrambled_state(algorithm, algorithm_type.value)

        # Render
        self.render_cube_3d(cube, algorithm_type, output_path, slot)
