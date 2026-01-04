"""Command-line interface for the visualizer"""

import argparse
import sys
from .core.notation import NotationParser
from .algorithms.algorithm_types import AlgorithmType
from .algorithms.inverter import AlgorithmInverter
from .rendering.colors import ColorScheme
from .rendering.renderer_2d import Renderer2D
from .rendering.renderer_3d import Renderer3D


class CLI:
    """Command-line interface for the visualizer"""

    def __init__(self):
        self.parser = self._create_parser()

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create argument parser"""
        parser = argparse.ArgumentParser(
            description="Rubik's Cube Last Layer Visualizer",
            epilog="""
Examples:
  %(prog)s "R U R' U'" -o oll_case.png
  %(prog)s "R U R' U' R' F R F'" -t oll -o sune.png
  %(prog)s "x R' U R' D2 R U' R' D2 R2" -t pll -v 3d -o tperm.png
            """,
        )

        parser.add_argument(
            "algorithm",
            type=str,
            help="Algorithm in Singmaster notation (e.g., \"R U R' U'\")",
        )

        parser.add_argument(
            "-o",
            "--output",
            type=str,
            default="output.png",
            help="Output PNG file path (default: output.png)",
        )

        parser.add_argument(
            "-t",
            "--type",
            type=str,
            choices=["oll", "pll", "zbll", "last_slot"],
            default="oll",
            help="Algorithm type (default: oll)",
        )

        parser.add_argument(
            "-v",
            "--view",
            type=str,
            choices=["2d", "3d"],
            default="2d",
            help="Visualization mode (default: 2d)",
        )

        parser.add_argument(
            "-c", "--colors", type=str, help="Custom color scheme (JSON file path)"
        )

        parser.add_argument(
            "--sticker-size",
            type=int,
            default=60,
            help="Sticker size in pixels for 2D mode (default: 60)",
        )

        parser.add_argument(
            "--border-width",
            type=int,
            default=3,
            help="Border width in pixels for 2D mode (default: 3)",
        )

        parser.add_argument(
            "--margin",
            type=int,
            default=10,
            help="Margin in pixels for 2D mode (default: 10)",
        )

        parser.add_argument(
            "--slot",
            type=int,
            default=0,
            choices=[0, 1, 2, 3],
            help="F2L slot for last_slot type (0=FR, 1=FL, 2=BL, 3=BR, default: 0)",
        )

        return parser

    def run(self, args=None) -> None:
        """
        Execute CLI

        Args:
            args: Command line arguments (uses sys.argv if None)
        """
        parsed_args = self.parser.parse_args(args)

        try:
            # Validate algorithm
            if not NotationParser.validate_algorithm(parsed_args.algorithm):
                print(f"Error: Invalid algorithm notation: {parsed_args.algorithm}")
                sys.exit(1)

            # Load color scheme
            if parsed_args.colors:
                try:
                    color_scheme = ColorScheme.from_json_file(parsed_args.colors)
                except Exception as e:
                    print(f"Error loading color scheme: {e}")
                    sys.exit(1)
            else:
                color_scheme = ColorScheme()

            # Get algorithm type
            algorithm_type = AlgorithmType.from_string(parsed_args.type)

            # Render based on view mode
            if parsed_args.view == "2d":
                renderer = Renderer2D(
                    color_scheme=color_scheme,
                    sticker_size=parsed_args.sticker_size,
                    border_width=parsed_args.border_width,
                    margin=parsed_args.margin,
                )
                renderer.render_algorithm_case(
                    parsed_args.algorithm, algorithm_type, parsed_args.output
                )
            else:  # 3d
                renderer = Renderer3D(color_scheme=color_scheme)
                renderer.render_algorithm_case_3d(
                    parsed_args.algorithm,
                    algorithm_type,
                    parsed_args.output,
                    slot=parsed_args.slot,
                )

            print(f"Successfully generated visualization: {parsed_args.output}")

        except Exception as e:
            print(f"Error: {e}")
            import traceback

            traceback.print_exc()
            sys.exit(1)


def main():
    """Entry point for CLI"""
    cli = CLI()
    cli.run()


if __name__ == "__main__":
    main()
