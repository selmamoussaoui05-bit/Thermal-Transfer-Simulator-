class Materials:
    def __init__(self):
        self.materials = {
            "Concrete": 1.7,
            "Brick": 0.7,
            "Wood": 0.15,
            "Insulation": 0.04
        }

    def show_materials(self):
        print("\nAvailable materials:")
        for material, conductivity in self.materials.items():
            print(material, "-", conductivity, "W/m.K")

    def get_conductivity(self, material):
        return self.materials.get(material)
