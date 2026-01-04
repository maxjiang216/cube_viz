"""Color scheme management"""

from typing import Dict, Tuple
import json


class ColorScheme:
    """Manages color schemes for cube visualization"""

    # Standard WCA color scheme
    STANDARD = {
        0: (255, 255, 255),  # White
        1: (255, 255, 0),    # Yellow
        2: (255, 165, 0),    # Orange
        3: (255, 0, 0),      # Red
        4: (0, 255, 0),      # Green
        5: (0, 0, 255),      # Blue
    }

    GREY = (128, 128, 128)  # For greyed-out pieces
    BLACK = (0, 0, 0)       # For borders
    WHITE = (255, 255, 255)  # For backgrounds

    def __init__(self, custom_colors: Dict[int, Tuple[int, int, int]] = None):
        """
        Initialize with standard or custom colors

        Args:
            custom_colors: Optional dictionary mapping color IDs (0-5) to RGB tuples
        """
        if custom_colors is not None:
            self.colors = custom_colors.copy()
        else:
            self.colors = self.STANDARD.copy()

    def get_color(self, color_id: int, greyed: bool = False) -> Tuple[int, int, int]:
        """
        Get RGB tuple for a color ID

        Args:
            color_id: Color ID (0-5)
            greyed: Whether to return grey color instead

        Returns:
            RGB tuple (r, g, b) with values 0-255
        """
        if greyed:
            return self.GREY

        return self.colors.get(color_id, self.GREY)

    @classmethod
    def from_hex(cls, hex_dict: Dict[int, str]) -> 'ColorScheme':
        """
        Create color scheme from hex values

        Args:
            hex_dict: Dictionary mapping color IDs to hex strings (e.g., '#FF0000')

        Returns:
            ColorScheme instance

        Example:
            >>> colors = ColorScheme.from_hex({
            ...     0: '#FFFFFF',  # White
            ...     1: '#FFFF00',  # Yellow
            ...     # ...
            ... })
        """
        rgb_dict = {}
        for color_id, hex_color in hex_dict.items():
            # Remove '#' if present
            hex_color = hex_color.lstrip('#')

            # Convert to RGB
            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)

            rgb_dict[int(color_id)] = (r, g, b)

        return cls(rgb_dict)

    @classmethod
    def from_json_file(cls, filepath: str) -> 'ColorScheme':
        """
        Load color scheme from JSON file

        Args:
            filepath: Path to JSON file

        Returns:
            ColorScheme instance

        Expected JSON format:
        {
            "0": "#FFFFFF",
            "1": "#FFFF00",
            ...
        }
        or
        {
            "0": [255, 255, 255],
            "1": [255, 255, 0],
            ...
        }
        """
        with open(filepath, 'r') as f:
            data = json.load(f)

        # Check if values are hex strings or RGB arrays
        first_value = next(iter(data.values()))

        if isinstance(first_value, str):
            # Hex format
            return cls.from_hex(data)
        elif isinstance(first_value, (list, tuple)):
            # RGB format
            rgb_dict = {int(k): tuple(v) for k, v in data.items()}
            return cls(rgb_dict)
        else:
            raise ValueError("Invalid color scheme format in JSON file")

    def to_dict(self) -> Dict[int, Tuple[int, int, int]]:
        """
        Export color scheme as dictionary

        Returns:
            Dictionary mapping color IDs to RGB tuples
        """
        return self.colors.copy()

    def to_hex_dict(self) -> Dict[int, str]:
        """
        Export color scheme as hex dictionary

        Returns:
            Dictionary mapping color IDs to hex strings
        """
        hex_dict = {}
        for color_id, (r, g, b) in self.colors.items():
            hex_dict[color_id] = f'#{r:02x}{g:02x}{b:02x}'
        return hex_dict
