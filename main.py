import pygame
import constants
from border import DrawBorders
from grid import Grid
from rules import ConwayRule
from set_state import SetState

pygame.init()
screen = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT))
clock = pygame.time.Clock()
running = True

grid = Grid(screen, pygame)
border = DrawBorders(screen, pygame)
play = False
conway_rule = None
dragging = False

is_grid_called = False
x, y = -1, -1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            dragging = True
            x, y = pygame.mouse.get_pos()
            _set_state = SetState(x, y, grid)
            _set_state._set_state()
            x, y = -1, -1

        if event.type == pygame.MOUSEBUTTONUP:
            dragging = False

        if event.type == pygame.MOUSEMOTION and dragging:
            x, y = pygame.mouse.get_pos()
            _set_state = SetState(x, y, grid)
            _set_state._set_state()
            x, y = -1, -1

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                play = not play

    border._draw_border()
    if not is_grid_called:
        grid._draw_cells()
        is_grid_called = not is_grid_called
        conway_rule = ConwayRule(grid.cell_pos)
    for key, cell in grid.cell_pos.items():
        cell._draw_cell()

    if play:
        conway_rule._calculate_next_state()
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
