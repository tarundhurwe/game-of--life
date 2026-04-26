import constants
import random


class Grid:
    def __init__(self, screen, pygame):
        self.screen = screen
        self.pygame = pygame
        self.cell_pos = {}

    def _draw_cells(self):
        for row in range(
            constants.GRID_SIZE,
            constants.WIDTH - constants.GRID_SIZE,
            constants.GRID_SIZE,
        ):
            for col in range(
                constants.GRID_SIZE,
                constants.HEIGHT - constants.GRID_SIZE,
                constants.GRID_SIZE,
            ):
                cell = Cell(
                    row,
                    col,
                    row + constants.GRID_SIZE,
                    col + constants.GRID_SIZE,
                    self.pygame,
                    self.screen,
                )
                self.cell_pos[
                    (row, col, row + constants.GRID_SIZE, col + constants.GRID_SIZE)
                ] = cell


class Cell:
    def __init__(self, x1, y1, x2, y2, pygame, screen, is_alive=False):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.width = constants.GRID_SIZE
        self.height = constants.GRID_SIZE
        self.alive = is_alive
        self.color = constants.WHITE
        self.pygame = pygame
        self.screen = screen

    def _draw_cell(self):
        self.pygame.draw.rect(
            self.screen, self.color, (self.x1, self.y1, self.width, self.height)
        )
        self._draw_borders()

    def _change_state(self):
        if self.alive:
            self.color = constants.GREEN
        else:
            self.color = constants.WHITE

    def _draw_borders(self):
        self.pygame.draw.line(
            self.screen, constants.RED, (self.x1, self.y1), (self.x2, self.y1), 1
        )
        self.pygame.draw.line(
            self.screen, constants.RED, (self.x1, self.y2), (self.x2, self.y2), 1
        )
        self.pygame.draw.line(
            self.screen, constants.RED, (self.x1, self.y1), (self.x1, self.y2), 1
        )
        self.pygame.draw.line(
            self.screen, constants.RED, (self.x2, self.y1), (self.x2, self.y2), 1
        )
