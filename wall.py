class Wall:
    def __init__(self, thickness, area, conductivity):
        self.thickness = thickness
        self.area = area
        self.conductivity = conductivity

    def conduction_resistance(self):
        return self.thickness / (self.conductivity * self.area)
