# WallTherm
# Heat Transfer Calculator & Simulator
# L3 Physics - POO Project
from wall import Wall
from environment import Environment
from heat_transfer import HeatTransfer


# Create the wall
wall = Wall(
    thickness=0.20,
    area=10,
    conductivity=0.8
)

# Create the environment
environment = Environment(
    indoor_temp=25,
    outdoor_temp=5,
    h=10
)

# Create the heat transfer system
system = HeatTransfer(wall, environment)


# Display results
print("Welcome to WallTherm!")
print("----------------------")

print(
    "Total thermal resistance:",
    round(system.total_resistance(), 3),
    "K/W"
)

print(
    "Heat transfer rate:",
    round(system.heat_rate(), 2),
    "W"
)

print(
    "Outer surface temperature:",
    round(system.outer_surface_temperature(), 2),
    "°C"
)
