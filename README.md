# Thermal-Transfer-Simulator-
A Python OOP project for simulating heat transfer through materials. Visibility

# WallTherm - Heat Transfer Simulator

## Project Description

WallTherm is a Python-based scientific calculator and simulation tool designed to study heat transfer through a wall.

The program models two successive heat transfer mechanisms:

- Heat conduction through a solid wall.
- Heat convection from the outer wall surface to the surrounding air.

It also compares the thermal performance of four different wall materials.

## Physical Model

The system consists of a wall separating indoor and outdoor environments.

The model assumes:

- Steady-state heat transfer.
- One-dimensional heat transfer.
- Homogeneous wall material.
- Constant thermal conductivity.
- Constant convection coefficient.
- No internal heat generation.
- No thermal radiation.

## Mathematical Equations

### 1. Conduction Resistance

R_wall = e / (k * A)

### 2. Convection Resistance

R_conv = 1 / (h * A)

### 3. Total Thermal Resistance

R_total = R_wall + R_conv

### 4. Heat Transfer Rate

Q = (T_indoor - T_outdoor) / R_total

### 5. Outer Surface Temperature

T_surface = T_outdoor + Q / (h * A)

## Materials

The program compares four materials:

| Material | Thermal Conductivity (W/m.K) |
|----------|------------------------------|
| Concrete | 1.7 |
| Brick | 0.7 |
| Wood | 0.15 |
| Insulation | 0.04 |

These are illustrative values. Actual conductivity depends on material composition and conditions.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Matplotlib

## Project Structure

WallTherm/

- main.py
- wall.py
- environment.py
- heat_transfer.py
- materials.py
- README.md

## How to Run

1. Install Python.
2. Install Matplotlib:

   pip install matplotlib

3. Download or clone the repository.
4. Open a terminal in the project folder.
5. Run:

   python main.py

6. Enter the required wall and environmental properties.
7. View the calculation results and material comparison graph.

## Main Features

- Interactive scientific calculator.
- Input validation.
- Thermal resistance calculations.
- Heat transfer rate calculation.
- Outer surface temperature calculation.
- Comparison of different wall materials.
- Graphical visualization using Matplotlib.

## Authors

- MOUSSAOUI Selma 232331682209
- HADDADI Besma 242431420811

## Academic Project

Object-Oriented Programming (POO)
L3 Physics – USTHB
Academic Year: 2026–2027

This project was developed as part of an Object-Oriented Programming course to apply Python programming concepts to a practical heat transfer problem.
