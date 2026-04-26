import constants


class ConwayRule:
    def __init__(self, cell_dictionary):
        self.cell_dictionary = cell_dictionary
        self.directions = [
            (0, -constants.GRID_SIZE),
            (0, constants.GRID_SIZE),
            (constants.GRID_SIZE, 0),
            (-constants.GRID_SIZE, 0),
            (constants.GRID_SIZE, constants.GRID_SIZE),
            (-constants.GRID_SIZE, -constants.GRID_SIZE),
            (constants.GRID_SIZE, -constants.GRID_SIZE),
            (-constants.GRID_SIZE, constants.GRID_SIZE),
        ]

    def _calculate_next_state(self):

        state_dictionary = {}

        for cell_coordinate, cell_instance in self.cell_dictionary.items():
            x1, y1, x2, y2 = cell_coordinate
            alive_neighbors = 0

            for new_x, new_y in self.directions:
                key = (x1 + new_x, y1 + new_y, x2 + new_x, y2 + new_y)

                if key in self.cell_dictionary and self.cell_dictionary.get(key).alive:
                    alive_neighbors += 1

            if cell_instance.alive:
                if alive_neighbors < 2 or alive_neighbors > 3:
                    state_dictionary[cell_coordinate] = False
                else:
                    state_dictionary[cell_coordinate] = True
            else:
                if alive_neighbors == 3:
                    state_dictionary[cell_coordinate] = True
                else:
                    state_dictionary[cell_coordinate] = False

        for coordinate, state in state_dictionary.items():
            cell = self.cell_dictionary[coordinate]
            cell.alive = state
            cell._change_state()
