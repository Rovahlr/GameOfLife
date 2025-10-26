import numpy as np
from model.Gameoflife import GameOfLife


def main():
    """Main entry point: initialize the game and start the simulation."""
    initial_frame = np.array([
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 1, 1, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
    ])

    game = GameOfLife(initial_state=initial_frame)
    game.run(delay=1)


if __name__ == "__main__":
    main()
