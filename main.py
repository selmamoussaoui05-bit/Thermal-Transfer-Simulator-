# WallTherm
# Heat Transfer Calculator & Simulator
# L3 Physics - POO Project


import matplotlib.pyplot as plt

from wall import Wall
from environment import Environment
from heat_transfer import HeatTransfer
from materials import Materials


print("Welcome to WallTherm!")
print("======================")


# Create materials
materials = Materials()
materials.show_materials()


# Select wall material
material_name = input("\nChoose a material: ").strip().title()
conductivity = materials.get_conductivity(material_name)


if conductivity is None:
    print("Invalid material selection!")

else:

    # Wall properties
    print("\n--- Wall Properties ---")

    thickness = float(input("Wall thickness (m): "))
    area = float(input("Wall area (m2): "))


    # Environment properties
    print("\n--- Environment Properties ---")

    indoor_temp = float(input("Indoor temperature (°C): "))
    outdoor_temp = float(input("Outdoor temperature (°C): "))
    h = float(input("Convection coefficient (W/m2.K): "))


    # Create objects
    wall = Wall(thickness, area, conductivity)

    environment = Environment(
        indoor_temp,
        outdoor_temp,
        h
    )

    system = HeatTransfer(wall, environment)


    # Display results
    print("\n--- RESULTS ---")

    print("Selected material:", material_name)

    print("Thermal conductivity:",
          conductivity, "W/m.K")

    print("Wall resistance:",
          round(wall.conduction_resistance(), 4), "K/W")

    print("Total resistance:",
          round(system.total_resistance(), 4), "K/W")

    print("Heat transfer rate:",
          round(system.heat_rate(), 2), "W")

    print("Outer surface temperature:",
          round(system.outer_surface_temperature(), 2), "°C")


    # Compare all materials
    print("\n--- MATERIAL COMPARISON ---")

    material_names = []
    heat_rates = []

    for name, k in materials.materials.items():

        test_wall = Wall(thickness, area, k)

        test_system = HeatTransfer(
            test_wall,
            environment
        )

        Q = test_system.heat_rate()

        material_names.append(name)
        heat_rates.append(Q)

        print(name, ":", round(Q, 2), "W")


    # Create graph
    plt.figure(figsize=(8, 5))

    plt.bar(material_names, heat_rates)

    plt.xlabel("Wall Material")
    plt.ylabel("Heat Transfer Rate (W)")
    plt.title("Heat Transfer Rate Comparison")

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.show()


   
    
