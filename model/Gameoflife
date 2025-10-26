import numpy as np
import os
import time


class GameOfLife:
    def __init__(self, rows=7, cols=7, initial_state=None):
        self.rows = rows
        self.cols = cols
        if initial_state is not None:
            self.frame = initial_state
        else:
            self.frame = np.zeros((rows, cols), dtype=int)

    def compute_number_of_neighbors(self, padded_frame, i, j):
        #Compute the number of living neighbors for cell (i, j).
        neighborhood = padded_frame[i-1:i+2, j-1:j+2]
        return np.sum(neighborhood) - padded_frame[i, j]

    def compute_next_frame(self):
        #Update the grid according to the Game of Life rules.
        padded_frame = np.pad(self.frame, 1, mode="constant")#for easer calcul for neighbors
        next_frame = np.zeros_like(self.frame)

        for i in range(1, padded_frame.shape[0] - 1):
            for j in range(1, padded_frame.shape[1] - 1):
                alive_neighbors = self.compute_number_of_neighbors(padded_frame, i, j)
                cell = padded_frame[i, j]

                #Updates the cell with game rules
                if cell == 1 and alive_neighbors in [2, 3]:
                    next_frame[i-1, j-1] = 1
                elif cell == 0 and alive_neighbors == 3:
                    next_frame[i-1, j-1] = 1

        self.frame = next_frame

    def __str__(self):
        #representation the grid (1 = alive, 0 = dead).
        display_grid = np.where(self.frame == 1, "1", "0")
        return "\n".join(" ".join(row) for row in display_grid)

    def run(self, delay=1):
        #Run the simulation, printing the grid at each iteration.
        try:
            while True:
                os.system("cls" if os.name == "nt" else "clear")
                print(self)
                time.sleep(delay)
                self.compute_next_frame()
        except KeyboardInterrupt:
            print("\nSimulation stopped by user.")
