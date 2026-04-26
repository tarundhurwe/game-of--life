import constants


class SetState:
    def __init__(self, x, y, grid):
        self.x = x
        self.y = y
        self.grid = grid

    def _set_state(self):
        x1 = self.x - self.x % constants.GRID_SIZE
        y1 = self.y - self.y % constants.GRID_SIZE
        x2 = x1 + constants.GRID_SIZE
        y2 = y1 + constants.GRID_SIZE
        if self.x >= 0 and self.y >= 0:
            cell = self.grid.cell_pos.get((x1, y1, x2, y2))
            if cell:
                cell.alive = not cell.alive
                cell._change_state()
