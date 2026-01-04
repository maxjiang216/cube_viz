# Rubik's Cube Last Layer Visualizer

A Python tool that generates PNG visualizations of Rubik's Cube last layer cases from algorithm notation.

## Features

- **Input**: Algorithms in Singmaster notation (e.g., `R U R' U'`)
- **Output**: PNG images showing the last layer case **before** applying the algorithm
- **View Modes**:
  - 2D top-down view (default) - clean, standard layout
  - 3D isometric view - for last slot/ZBLS algorithms
- **Algorithm Types**: OLL, PLL, ZBLL, Last Slot (determines which pieces to grey out)
- **Customization**: Color schemes, sticker sizes, borders

## Installation

```bash
# Clone or navigate to the repository
cd cube-visualizer

# Install dependencies
pip install -r requirements.txt

# Install the package
pip install -e .
```

## Quick Start

```bash
# Basic OLL case (default 2D view)
cube-viz "R U R' U'" -o sune.png

# Sune OLL case
cube-viz "R U R' U' R' F R F'" -t oll -o sune_full.png

# T-Perm PLL case
cube-viz "R U R' U' R' F R2 U' R' U' R U R' F'" -t pll -o tperm.png

# 3D view for last slot algorithm
cube-viz "R U R' U' R U R'" -t last_slot -v 3d -o lastslot.png

# Custom sticker size
cube-viz "R U R' U'" --sticker-size 80 -o large_sune.png
```

## Usage

### Command Line Interface

```bash
cube-viz <algorithm> [options]
```

**Arguments:**
- `algorithm`: Algorithm in Singmaster notation (required)

**Options:**
- `-o, --output`: Output PNG file path (default: `output.png`)
- `-t, --type`: Algorithm type - `oll`, `pll`, `zbll`, `last_slot` (default: `oll`)
- `-v, --view`: Visualization mode - `2d`, `3d` (default: `2d`)
- `-c, --colors`: Custom color scheme JSON file path
- `--sticker-size`: Sticker size in pixels for 2D mode (default: 60)
- `--border-width`: Border width in pixels for 2D mode (default: 3)
- `--margin`: Margin in pixels for 2D mode (default: 10)
- `--slot`: F2L slot for last_slot type (0=FR, 1=FL, 2=BL, 3=BR)

### Python API

```python
from cube_visualizer.core.cube import Cube
from cube_visualizer.algorithms.inverter import AlgorithmInverter
from cube_visualizer.algorithms.algorithm_types import AlgorithmType
from cube_visualizer.rendering.renderer_2d import Renderer2D
from cube_visualizer.rendering.colors import ColorScheme

# Method 1: Direct rendering
renderer = Renderer2D()
renderer.render_algorithm_case(
    "R U R' U'",
    AlgorithmType.OLL,
    "output.png"
)

# Method 2: Manual cube manipulation
cube = AlgorithmInverter.get_scrambled_state("R U R' U'")
renderer = Renderer2D()
renderer.render_last_layer(cube, AlgorithmType.OLL, "output.png")

# Method 3: Custom colors
custom_colors = ColorScheme.from_hex({
    0: '#FFFFFF',  # White
    1: '#FFFF00',  # Yellow
    2: '#FFA500',  # Orange
    3: '#FF0000',  # Red
    4: '#00FF00',  # Green
    5: '#0000FF',  # Blue
})
renderer = Renderer2D(color_scheme=custom_colors)
renderer.render_algorithm_case("R U R' U'", AlgorithmType.OLL, "custom.png")
```

## Algorithm Types

### OLL (Orient Last Layer)
Shows only the U face orientation. Side face colors are greyed out.

```bash
cube-viz "R U R' U' R' F R F'" -t oll -o oll.png
```

### PLL (Permute Last Layer)
Shows the U face and top row of side faces (all pieces oriented correctly).

```bash
cube-viz "R U R' U' R' F R2 U' R' U' R U R' F'" -t pll -o pll.png
```

### ZBLL (Zborowski-Bruchem Last Layer)
Shows full last layer state (both orientation and permutation).

```bash
cube-viz "R U R' U' R' F R F'" -t zbll -o zbll.png
```

### Last Slot
Shows the last F2L pair and last layer in 3D view.

```bash
cube-viz "R U R' U' R U R'" -t last_slot -v 3d -o lastslot.png
```

## Singmaster Notation

Supported moves:
- **Basic moves**: `U`, `D`, `L`, `R`, `F`, `B`
- **Modifiers**: `'` (prime/inverse), `2` (double turn)
- **Wide moves**: `Uw`, `Dw`, `Lw`, `Rw`, `Fw`, `Bw`
- **Slice moves**: `M`, `E`, `S`
- **Rotations**: `x`, `y`, `z`

Examples:
- `R U R'` - R, then U, then R prime
- `R2 U2 R2` - R double, U double, R double
- `Rw U M'` - Wide R, U, M prime

## Custom Color Schemes

Create a JSON file with custom colors:

```json
{
    "0": "#FFFFFF",
    "1": "#FFFF00",
    "2": "#FFA500",
    "3": "#FF0000",
    "4": "#00FF00",
    "5": "#0000FF"
}
```

Or use RGB arrays:

```json
{
    "0": [255, 255, 255],
    "1": [255, 255, 0],
    "2": [255, 165, 0],
    "3": [255, 0, 0],
    "4": [0, 255, 0],
    "5": [0, 0, 255]
}
```

Then use it:

```bash
cube-viz "R U R' U'" -c custom_colors.json -o output.png
```

## Project Structure

```
cube-visualizer/
├── cube_visualizer/
│   ├── core/
│   │   ├── cube.py              # Cube state representation
│   │   ├── moves.py             # Move execution engine
│   │   └── notation.py          # Singmaster notation parser
│   ├── algorithms/
│   │   ├── inverter.py          # Algorithm inversion logic
│   │   └── algorithm_types.py   # OLL/PLL/ZBLL rules
│   ├── rendering/
│   │   ├── colors.py            # Color scheme management
│   │   ├── renderer_2d.py       # 2D top-down renderer
│   │   └── renderer_3d.py       # 3D isometric renderer
│   └── cli.py                   # Command-line interface
├── requirements.txt
├── setup.py
└── README.md
```

## How It Works

1. **Parse Algorithm**: Convert Singmaster notation to individual moves
2. **Invert Algorithm**: Reverse and invert each move to get scrambled state
3. **Apply to Cube**: Start with solved cube, apply inverted algorithm
4. **Render**: Generate PNG based on view mode and algorithm type

Example: For algorithm `R U R' U'`:
- Inverted: `U R U' R'`
- Apply to solved cube → scrambled state (what the algorithm solves)
- Render the scrambled state

## Common Algorithms

```bash
# Sune (OLL)
cube-viz "R U R' U R U2 R'" -t oll -o sune.png

# Anti-Sune (OLL)
cube-viz "R U2 R' U' R U' R'" -t oll -o antisune.png

# T-Perm (PLL)
cube-viz "R U R' U' R' F R2 U' R' U' R U R' F'" -t pll -o tperm.png

# Y-Perm (PLL)
cube-viz "F R U' R' U' R U R' F' R U R' U' R' F R F'" -t pll -o yperm.png

# Sexy Move
cube-viz "R U R' U'" -o sexy.png
```

## Dependencies

- **numpy** (≥1.24.0): Efficient cube state representation
- **Pillow** (≥10.0.0): 2D rendering and PNG output
- **matplotlib** (≥3.7.0): 3D isometric rendering

## License

MIT License

## Author

Max Jiang
