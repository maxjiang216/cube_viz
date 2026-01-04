"""Move definitions and execution"""

import numpy as np
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .cube import Cube


class MoveExecutor:
    """Executes moves on a Cube object"""

    @staticmethod
    def rotate_face_matrix(matrix: np.ndarray, clockwise: bool = True) -> np.ndarray:
        """
        Rotate a 3x3 matrix 90 degrees

        Args:
            matrix: 3x3 numpy array
            clockwise: True for clockwise, False for counter-clockwise

        Returns:
            Rotated matrix
        """
        if clockwise:
            return np.rot90(matrix, k=-1)  # -1 = clockwise
        else:
            return np.rot90(matrix, k=1)   # 1 = counter-clockwise

    @staticmethod
    def execute_R(cube: 'Cube', clockwise: bool = True) -> None:
        """Execute R move (Right face)"""
        # Rotate the R face
        cube.faces['R'] = MoveExecutor.rotate_face_matrix(cube.faces['R'], clockwise)

        # Save affected edges
        if clockwise:
            temp = cube.faces['F'][:, 2].copy()
            cube.faces['F'][:, 2] = cube.faces['D'][:, 2]
            cube.faces['D'][:, 2] = cube.faces['B'][::-1, 0]
            cube.faces['B'][:, 0] = cube.faces['U'][::-1, 2]
            cube.faces['U'][:, 2] = temp
        else:
            temp = cube.faces['F'][:, 2].copy()
            cube.faces['F'][:, 2] = cube.faces['U'][:, 2]
            cube.faces['U'][:, 2] = cube.faces['B'][::-1, 0]
            cube.faces['B'][:, 0] = cube.faces['D'][::-1, 2]
            cube.faces['D'][:, 2] = temp

    @staticmethod
    def execute_L(cube: 'Cube', clockwise: bool = True) -> None:
        """Execute L move (Left face)"""
        # Rotate the L face
        cube.faces['L'] = MoveExecutor.rotate_face_matrix(cube.faces['L'], clockwise)

        # Save affected edges
        if clockwise:
            temp = cube.faces['F'][:, 0].copy()
            cube.faces['F'][:, 0] = cube.faces['U'][:, 0]
            cube.faces['U'][:, 0] = cube.faces['B'][::-1, 2]
            cube.faces['B'][:, 2] = cube.faces['D'][::-1, 0]
            cube.faces['D'][:, 0] = temp
        else:
            temp = cube.faces['F'][:, 0].copy()
            cube.faces['F'][:, 0] = cube.faces['D'][:, 0]
            cube.faces['D'][:, 0] = cube.faces['B'][::-1, 2]
            cube.faces['B'][:, 2] = cube.faces['U'][::-1, 0]
            cube.faces['U'][:, 0] = temp

    @staticmethod
    def execute_U(cube: 'Cube', clockwise: bool = True) -> None:
        """Execute U move (Up/Top face)"""
        # Rotate the U face
        cube.faces['U'] = MoveExecutor.rotate_face_matrix(cube.faces['U'], clockwise)

        # Save affected edges
        if clockwise:
            temp = cube.faces['F'][0, :].copy()
            cube.faces['F'][0, :] = cube.faces['R'][0, :]
            cube.faces['R'][0, :] = cube.faces['B'][0, :]
            cube.faces['B'][0, :] = cube.faces['L'][0, :]
            cube.faces['L'][0, :] = temp
        else:
            temp = cube.faces['F'][0, :].copy()
            cube.faces['F'][0, :] = cube.faces['L'][0, :]
            cube.faces['L'][0, :] = cube.faces['B'][0, :]
            cube.faces['B'][0, :] = cube.faces['R'][0, :]
            cube.faces['R'][0, :] = temp

    @staticmethod
    def execute_D(cube: 'Cube', clockwise: bool = True) -> None:
        """Execute D move (Down/Bottom face)"""
        # Rotate the D face
        cube.faces['D'] = MoveExecutor.rotate_face_matrix(cube.faces['D'], clockwise)

        # Save affected edges
        if clockwise:
            temp = cube.faces['F'][2, :].copy()
            cube.faces['F'][2, :] = cube.faces['L'][2, :]
            cube.faces['L'][2, :] = cube.faces['B'][2, :]
            cube.faces['B'][2, :] = cube.faces['R'][2, :]
            cube.faces['R'][2, :] = temp
        else:
            temp = cube.faces['F'][2, :].copy()
            cube.faces['F'][2, :] = cube.faces['R'][2, :]
            cube.faces['R'][2, :] = cube.faces['B'][2, :]
            cube.faces['B'][2, :] = cube.faces['L'][2, :]
            cube.faces['L'][2, :] = temp

    @staticmethod
    def execute_F(cube: 'Cube', clockwise: bool = True) -> None:
        """Execute F move (Front face)"""
        # Rotate the F face
        cube.faces['F'] = MoveExecutor.rotate_face_matrix(cube.faces['F'], clockwise)

        # Save affected edges
        if clockwise:
            temp = cube.faces['U'][2, :].copy()
            cube.faces['U'][2, :] = cube.faces['L'][::-1, 2]
            cube.faces['L'][:, 2] = cube.faces['D'][0, :]
            cube.faces['D'][0, :] = cube.faces['R'][::-1, 0]
            cube.faces['R'][:, 0] = temp
        else:
            temp = cube.faces['U'][2, :].copy()
            cube.faces['U'][2, :] = cube.faces['R'][:, 0]
            cube.faces['R'][:, 0] = cube.faces['D'][0, ::-1]
            cube.faces['D'][0, :] = cube.faces['L'][:, 2]
            cube.faces['L'][:, 2] = temp[::-1]

    @staticmethod
    def execute_B(cube: 'Cube', clockwise: bool = True) -> None:
        """Execute B move (Back face)"""
        # Rotate the B face
        cube.faces['B'] = MoveExecutor.rotate_face_matrix(cube.faces['B'], clockwise)

        # Save affected edges
        if clockwise:
            temp = cube.faces['U'][0, :].copy()
            cube.faces['U'][0, :] = cube.faces['R'][:, 2]
            cube.faces['R'][:, 2] = cube.faces['D'][2, ::-1]
            cube.faces['D'][2, :] = cube.faces['L'][:, 0]
            cube.faces['L'][:, 0] = temp[::-1]
        else:
            temp = cube.faces['U'][0, :].copy()
            cube.faces['U'][0, :] = cube.faces['L'][::-1, 0]
            cube.faces['L'][:, 0] = cube.faces['D'][2, :]
            cube.faces['D'][2, :] = cube.faces['R'][::-1, 2]
            cube.faces['R'][:, 2] = temp

    @staticmethod
    def execute_M(cube: 'Cube', direction: int = 1) -> None:
        """
        Execute M move (Middle slice, between L and R)
        M follows L direction (down when looking at L face)

        direction: 1 for M, -1 for M'
        """
        if direction == 1:
            temp = cube.faces['F'][:, 1].copy()
            cube.faces['F'][:, 1] = cube.faces['U'][:, 1]
            cube.faces['U'][:, 1] = cube.faces['B'][::-1, 1]
            cube.faces['B'][:, 1] = cube.faces['D'][::-1, 1]
            cube.faces['D'][:, 1] = temp
        else:
            temp = cube.faces['F'][:, 1].copy()
            cube.faces['F'][:, 1] = cube.faces['D'][:, 1]
            cube.faces['D'][:, 1] = cube.faces['B'][::-1, 1]
            cube.faces['B'][:, 1] = cube.faces['U'][::-1, 1]
            cube.faces['U'][:, 1] = temp

    @staticmethod
    def execute_E(cube: 'Cube', direction: int = 1) -> None:
        """
        Execute E move (Equator slice, between U and D)
        E follows D direction

        direction: 1 for E, -1 for E'
        """
        if direction == 1:
            temp = cube.faces['F'][1, :].copy()
            cube.faces['F'][1, :] = cube.faces['L'][1, :]
            cube.faces['L'][1, :] = cube.faces['B'][1, :]
            cube.faces['B'][1, :] = cube.faces['R'][1, :]
            cube.faces['R'][1, :] = temp
        else:
            temp = cube.faces['F'][1, :].copy()
            cube.faces['F'][1, :] = cube.faces['R'][1, :]
            cube.faces['R'][1, :] = cube.faces['B'][1, :]
            cube.faces['B'][1, :] = cube.faces['L'][1, :]
            cube.faces['L'][1, :] = temp

    @staticmethod
    def execute_S(cube: 'Cube', direction: int = 1) -> None:
        """
        Execute S move (Standing slice, between F and B)
        S follows F direction

        direction: 1 for S, -1 for S'
        """
        if direction == 1:
            temp = cube.faces['U'][1, :].copy()
            cube.faces['U'][1, :] = cube.faces['L'][::-1, 1]
            cube.faces['L'][:, 1] = cube.faces['D'][1, :]
            cube.faces['D'][1, :] = cube.faces['R'][::-1, 0]
            cube.faces['R'][:, 1] = temp
        else:
            temp = cube.faces['U'][1, :].copy()
            cube.faces['U'][1, :] = cube.faces['R'][:, 1]
            cube.faces['R'][:, 1] = cube.faces['D'][1, ::-1]
            cube.faces['D'][1, :] = cube.faces['L'][:, 1]
            cube.faces['L'][:, 1] = temp[::-1]

    @staticmethod
    def execute_move(cube: 'Cube', move: str) -> None:
        """
        Execute a single move on the cube

        Args:
            cube: Cube object to modify
            move: Move in Singmaster notation (e.g., 'R', "R'", 'R2', 'Rw', "M'")
        """
        # Parse the move
        if not move:
            return

        # Handle wide moves (e.g., Rw, Uw)
        is_wide = 'w' in move
        base_move = move[0]

        # Determine modifier
        if move.endswith("'"):
            modifier = "'"
        elif move.endswith("2"):
            modifier = "2"
        else:
            modifier = ""

        # Execute the move
        if base_move in ['R', 'L', 'U', 'D', 'F', 'B']:
            # Basic face moves
            clockwise = (modifier != "'")

            if base_move == 'R':
                if is_wide:
                    MoveExecutor.execute_R(cube, clockwise)
                    MoveExecutor.execute_M(cube, -1 if clockwise else 1)
                else:
                    MoveExecutor.execute_R(cube, clockwise)
            elif base_move == 'L':
                if is_wide:
                    MoveExecutor.execute_L(cube, clockwise)
                    MoveExecutor.execute_M(cube, 1 if clockwise else -1)
                else:
                    MoveExecutor.execute_L(cube, clockwise)
            elif base_move == 'U':
                if is_wide:
                    MoveExecutor.execute_U(cube, clockwise)
                    MoveExecutor.execute_E(cube, -1 if clockwise else 1)
                else:
                    MoveExecutor.execute_U(cube, clockwise)
            elif base_move == 'D':
                if is_wide:
                    MoveExecutor.execute_D(cube, clockwise)
                    MoveExecutor.execute_E(cube, 1 if clockwise else -1)
                else:
                    MoveExecutor.execute_D(cube, clockwise)
            elif base_move == 'F':
                if is_wide:
                    MoveExecutor.execute_F(cube, clockwise)
                    MoveExecutor.execute_S(cube, 1 if clockwise else -1)
                else:
                    MoveExecutor.execute_F(cube, clockwise)
            elif base_move == 'B':
                if is_wide:
                    MoveExecutor.execute_B(cube, clockwise)
                    MoveExecutor.execute_S(cube, -1 if clockwise else 1)
                else:
                    MoveExecutor.execute_B(cube, clockwise)

            # Handle double moves
            if modifier == "2":
                MoveExecutor.execute_move(cube, base_move + ('w' if is_wide else ''))

        elif base_move in ['M', 'E', 'S']:
            # Slice moves
            direction = -1 if modifier == "'" else 1

            if base_move == 'M':
                MoveExecutor.execute_M(cube, direction)
            elif base_move == 'E':
                MoveExecutor.execute_E(cube, direction)
            elif base_move == 'S':
                MoveExecutor.execute_S(cube, direction)

            # Handle double moves
            if modifier == "2":
                MoveExecutor.execute_move(cube, base_move)

        elif base_move in ['x', 'y', 'z']:
            # Cube rotations
            clockwise = (modifier != "'")

            if base_move == 'x':
                # Rotate entire cube on R axis
                MoveExecutor.execute_R(cube, clockwise)
                MoveExecutor.execute_M(cube, -1 if clockwise else 1)
                MoveExecutor.execute_L(cube, not clockwise)
            elif base_move == 'y':
                # Rotate entire cube on U axis
                MoveExecutor.execute_U(cube, clockwise)
                MoveExecutor.execute_E(cube, -1 if clockwise else 1)
                MoveExecutor.execute_D(cube, not clockwise)
            elif base_move == 'z':
                # Rotate entire cube on F axis
                MoveExecutor.execute_F(cube, clockwise)
                MoveExecutor.execute_S(cube, 1 if clockwise else -1)
                MoveExecutor.execute_B(cube, not clockwise)

            # Handle double rotations
            if modifier == "2":
                MoveExecutor.execute_move(cube, base_move)
