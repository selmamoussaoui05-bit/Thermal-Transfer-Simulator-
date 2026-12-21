from wall import Wall
from environment import Environment


class HeatTransfer:
    def __init__(self, wall, environment):
        self.wall = wall
        self.environment = environment

    def total_resistance(self):
        R_wall = self.wall.conduction_resistance()

        R_convection = 1 / (
            self.environment.h * self.wall.area
        )

        return R_wall + R_convection

    def heat_rate(self):
        delta_T = (
            self.environment.indoor_temp
            - self.environment.outdoor_temp
        )

        return delta_T / self.total_resistance()

    def outer_surface_temperature(self):
        Q = self.heat_rate()
        h = self.environment.h
        A = self.wall.area
        T_out = self.environment.outdoor_temp

        return T_out + Q / (h * A)
