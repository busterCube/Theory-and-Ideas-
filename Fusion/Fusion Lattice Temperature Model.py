import numpy as np
import matplotlib.pyplot as plt

# Constants
MEV_TO_J = 1.60218e-13  # Joules per MeV
SPECIFIC_HEAT_CNT = 710  # J/kg·K (approx. for CNT)
DENSITY_CNT = 1400       # kg/m³
THICKNESS = 1e-3         # meters (1 mm layer)
AREA = 1e-4              # m² (1 cm² patch)
MASS = DENSITY_CNT * THICKNESS * AREA  # kg

# Simulation parameters
time_steps = 1000
dt = 0.01  # seconds per step
initial_temp = 300  # Kelvin
ambient_temp = 300  # Kelvin
thermal_conductivity = 3000  # W/m·K (CNT)
radiative_loss_coeff = 5e-9  # simplified emissivity factor

# Energy input (from fusion + boron capture)
fusion_energy_MeV = 1e20  # total MeV over time
energy_per_step_J = (fusion_energy_MeV * MEV_TO_J) / time_steps

# Initialize temperature array
temperature = np.zeros(time_steps)
temperature[0] = initial_temp

# Simulation loop
for t in range(1, time_steps):
    # Heat gain
    dQ_in = energy_per_step_J

    # Heat loss (radiative + conductive)
    dQ_rad = radiative_loss_coeff * (temperature[t-1]**4 - ambient_temp**4) * dt
    dQ_cond = thermal_conductivity * AREA * (temperature[t-1] - ambient_temp) / THICKNESS * dt

    # Net heat change
    dQ_net = dQ_in - (dQ_rad + dQ_cond)

    # Temperature update
    dT = dQ_net / (MASS * SPECIFIC_HEAT_CNT)
    temperature[t] = temperature[t-1] + dT

# Plotting
plt.plot(np.arange(time_steps) * dt, temperature)
plt.xlabel('Time (s)')
plt.ylabel('Temperature (K)')
plt.title('Fusion Lattice Temperature Evolution')
plt.grid(True)
plt.show()