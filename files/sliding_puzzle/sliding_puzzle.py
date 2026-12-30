import copy
import random 

EMPTY_TILE = '█'

class SlidingPuzzle:

    def __init__(self, rows, cols):
        """ Create a sliding puzzle of 'rows' by 'cols' dimensions. """
        size = rows * cols
        self.rows = rows
        self.cols = cols
        self.tiles = list(range(1, size)) + [EMPTY_TILE]  # create a list of tiles with the last tile as EMPTY_TILE
        self.empty_pos = (rows - 1, cols - 1)

    def __getitem__(self, index):
        """ Allow indexing to access rows of the board. """
        row, col = index
        return self.tiles[row * self.cols + col]

    def __repr__(self):
        """ Provide a human-readable string representation of the board."""
        s = ''
        for r in range(self.rows):
            row = self.tiles[r*self.cols:(r+1)*self.cols]
            s += ' '.join([f'{tile:<3}' for tile in row]) + '\n'
        return s
    
    def get_empty_position(self):
        """ Return the (row, col) of the empty space (EMPTY_TILE). """
        return self.empty_pos
    
    def copy(self):
        """ Return a deep copy of the current board. """
        return copy.deepcopy(self)

    def swap(self, r1, c1, r2, c2):
        """ Swap the tiles at positions (r1, c1) and (r2, c2). """
        i1 = r1 * self.cols + c1
        i2 = r2 * self.cols + c2
        self.tiles[i1], self.tiles[i2] = self.tiles[i2], self.tiles[i1]

    def get_childeren(self):
        """ Generate all possible child boards from the current board by sliding
            each possible tile into the empty space.
        """
        children = []
        empty_r, empty_c = self.get_empty_position()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right
        for dr, dc in directions:
            new_r, new_c = empty_r + dr, empty_c + dc
            if 0 <= new_r < self.rows and 0 <= new_c < self.cols:
                child = self.copy()
                ct = child.tiles
                child.swap(empty_r, empty_c, new_r, new_c)
                child.empty_pos = (new_r, new_c)
                children.append(child)
        return children

    def __eq__(self, other):
        """ Check if two boards are equal. """
        return self.tiles == other.tiles

    def __hash__(self):
        """ Provide a hash based on the tiles for use in sets and dictionaries. """
        return hash(tuple(self.tiles))

