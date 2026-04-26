import constants


class DrawBorders:
    def __init__(self, screen, pygame):
        self.screen = screen
        self.pygame = pygame

    def _draw_border(self):
        points_and_width_dict = {
            (0, 0, constants.WIDTH, constants.GRID_SIZE): constants.WIDTH,
            (
                constants.WIDTH - constants.GRID_SIZE,
                0,
                constants.WIDTH,
                constants.HEIGHT,
            ): constants.HEIGHT,
            (
                0,
                constants.HEIGHT - constants.GRID_SIZE,
                constants.WIDTH,
                constants.HEIGHT,
            ): constants.WIDTH,
            (0, 0, constants.GRID_SIZE, constants.HEIGHT): constants.HEIGHT,
        }
        for k, value in points_and_width_dict.items():
            self.pygame.draw.rect(self.screen, constants.BLACK, k, value)
