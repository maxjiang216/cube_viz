"""2D top-down view renderer using Pillow"""

from PIL import Image, ImageDraw
import numpy as np
from typing import Tuple
from ..core.cube import Cube
from ..algorithms.algorithm_types import AlgorithmType, VisualizationRules
from .colors import ColorScheme


class Renderer2D:
    """Renders 2D top-down view of last layer"""

    def __init__(self,
                 color_scheme: ColorScheme = None,
                 sticker_size: int = 60,
                 border_width: int = 3,
                 margin: int = 10):
        """
        Initialize renderer with display parameters

        Args:
            color_scheme: Color scheme to use (default: standard WCA)
            sticker_size: Size of each sticker in pixels
            border_width: Width of borders between stickers
            margin: Margin around the entire image
        """
        self.color_scheme = color_scheme if color_scheme else ColorScheme()
        self.sticker_size = sticker_size
        self.border_width = border_width
        self.margin = margin

    def render_last_layer(self,
                         cube: Cube,
                         algorithm_type: AlgorithmType,
                         output_path: str) -> None:
        """
        Render last layer view to PNG (top-down view)

        Layout (looking down from above):
              [B B B]           <- back edge (horizontal)
          [L] [U U U] [R]       <- left edge (vertical), U face, right edge (vertical)
          [L] [U U U] [R]
          [L] [U U U] [R]
              [F F F]           <- front edge (horizontal)

        Args:
            cube: Cube state to render
            algorithm_type: Type of algorithm (determines greying)
            output_path: Path to save PNG file
        """
        # Get last layer state
        last_layer = cube.get_last_layer()

        # Side sticker size (flatter to show edge view from above)
        side_sticker_size = self.sticker_size // 2

        unit = self.sticker_size + self.border_width
        side_unit = side_sticker_size + self.border_width

        # Calculate image dimensions
        # All types show U face + side stickers
        # Width: margin + side (L) + U (3 stickers) + side (R) + margin
        width = 2 * self.margin + 2 * side_sticker_size + 3 * self.sticker_size + 4 * self.border_width
        # Height: margin + side (B) + U (3 stickers) + side (F) + margin
        height = 2 * self.margin + 2 * side_sticker_size + 3 * self.sticker_size + 4 * self.border_width
        u_x_start = self.margin + side_sticker_size + self.border_width
        u_y_start = self.margin + side_sticker_size + self.border_width

        # Create image
        img = Image.new('RGB', (width, height), ColorScheme.WHITE)
        draw = ImageDraw.Draw(img)

        # Draw U face (full 3x3)
        for row in range(3):
            for col in range(3):
                x = u_x_start + col * unit
                y = u_y_start + row * unit
                color_id = last_layer['U'][row, col]
                greyed = VisualizationRules.should_grey_sticker('U', row, col, algorithm_type, color_id)
                self._draw_sticker(draw, x, y, color_id, greyed, self.sticker_size)

        # Draw B face (top row only) - horizontal above U
        b_x_start = u_x_start
        b_y_start = self.margin
        for col in range(3):
            x = b_x_start + col * unit
            y = b_y_start
            color_id = last_layer['B'][col]
            greyed = VisualizationRules.should_grey_sticker('B', 0, col, algorithm_type, color_id)
            self._draw_sticker(draw, x, y, color_id, greyed, self.sticker_size, side_sticker_size)

        # Draw F face (top row only) - horizontal below U
        f_x_start = u_x_start
        f_y_start = u_y_start + 3 * unit
        for col in range(3):
            x = f_x_start + col * unit
            y = f_y_start
            color_id = last_layer['F'][col]
            greyed = VisualizationRules.should_grey_sticker('F', 0, col, algorithm_type, color_id)
            self._draw_sticker(draw, x, y, color_id, greyed, self.sticker_size, side_sticker_size)

        # Draw L face (top row only) - vertical to left of U
        l_x_start = self.margin
        l_y_start = u_y_start
        for row in range(3):
            x = l_x_start
            y = l_y_start + row * unit
            color_id = last_layer['L'][row]
            greyed = VisualizationRules.should_grey_sticker('L', 0, row, algorithm_type, color_id)
            self._draw_sticker(draw, x, y, color_id, greyed, side_sticker_size, self.sticker_size)

        # Draw R face (top row only) - vertical to right of U
        r_x_start = u_x_start + 3 * unit
        r_y_start = u_y_start
        for row in range(3):
            x = r_x_start
            y = r_y_start + row * unit
            color_id = last_layer['R'][row]
            greyed = VisualizationRules.should_grey_sticker('R', 0, row, algorithm_type, color_id)
            self._draw_sticker(draw, x, y, color_id, greyed, side_sticker_size, self.sticker_size)

        # Save image
        img.save(output_path)

    def _draw_sticker(self,
                     draw: ImageDraw.ImageDraw,
                     x: int,
                     y: int,
                     color_id: int,
                     greyed: bool = False,
                     width: int = None,
                     height: int = None) -> None:
        """
        Draw a single sticker at position (x, y)

        Args:
            draw: ImageDraw object
            x: X coordinate (top-left corner)
            y: Y coordinate (top-left corner)
            color_id: Color ID (0-5)
            greyed: Whether to grey out this sticker
            width: Sticker width (defaults to sticker_size)
            height: Sticker height (defaults to sticker_size)
        """
        # Default to square stickers
        if width is None:
            width = self.sticker_size
        if height is None:
            height = self.sticker_size

        # Get color
        color = self.color_scheme.get_color(color_id, greyed)

        # Draw sticker rectangle
        draw.rectangle(
            [x, y, x + width, y + height],
            fill=color,
            outline=ColorScheme.BLACK,
            width=self.border_width
        )

    def render_algorithm_case(self,
                              algorithm: str,
                              algorithm_type: AlgorithmType,
                              output_path: str) -> None:
        """
        Convenience method: render the case for a given algorithm

        Args:
            algorithm: Algorithm in Singmaster notation
            algorithm_type: Type of algorithm
            output_path: Path to save PNG file
        """
        from ..algorithms.inverter import AlgorithmInverter

        # Get scrambled state
        cube = AlgorithmInverter.get_scrambled_state(algorithm, algorithm_type.value)

        # Render
        self.render_last_layer(cube, algorithm_type, output_path)
