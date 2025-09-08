import numpy as np
import matplotlib.pyplot as plt

# Constants
BORON_CAPTURE_ENERGY = 2.3  # MeV per neutron captured
NEUTRON_ENERGY = 14.1       # MeV per neutron from D-T fusion
AVOGADRO = 6.022e23         # atoms/mol
BORON_MOLAR_MASS = 10.81    # g/mol

# Parameters (tunable)
boron_mass_mg = 5           # milligrams of Boron-10
neutron_flux = 1e18         # neutrons per second (from fusion core)
capture_cross_section = 3840e-28  # cm² (barns) for thermal neutrons
lattice_thickness_cm = 0.5  # thickness of boron layer
reaction_time_s = 1         # simulation duration in seconds

# Derived quantities
boron_atoms = (boron_mass_mg / 1000) / BORON_MOLAR_MASS * AVOGADRO
neutrons_total = neutron_flux * reaction_time_s

# Capture probability (simplified exponential attenuation)
capture_probability = 1 - np.exp(-boron_atoms * capture_cross_section * lattice_thickness_cm)
captured_neutrons = neutrons_total * capture_probability
energy_recovered_MeV = captured_neutrons * BORON_CAPTURE_ENERGY
residual_neutron_energy_MeV = (neutrons_total - captured_neutrons) * NEUTRON_ENERGY

# Output
print(f"Boron atoms available: {boron_atoms:.20e}")
print(f"Neutrons emitted: {neutrons_total:.20e}")
print(f"Capture probability: {capture_probability:.20e}")
print(f"Neutrons captured: {captured_neutrons:.20e}")
print(f"Energy recovered via capture: {energy_recovered_MeV:.20e} MeV")
print(f"Residual neutron radiation: {residual_neutron_energy_MeV:.20e} MeV")

# Chart 1: Neutron Capture Breakdown
neutron_labels = ['Captured Neutrons', 'Uncaptured Neutrons']
neutron_values = [captured_neutrons, neutrons_total - captured_neutrons]

plt.figure(figsize=(8, 5))
plt.bar(neutron_labels, neutron_values, color=['steelblue', 'salmon'])
plt.title('Neutron Capture Breakdown')
plt.ylabel('Neutron Count')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# Chart 2: Energy Distribution
energy_labels = ['Recovered Energy (Capture)', 'Residual Neutron Radiation']
energy_values = [energy_recovered_MeV, residual_neutron_energy_MeV]

plt.figure(figsize=(8, 5))
plt.bar(energy_labels, energy_values, color=['mediumseagreen', 'crimson'])
plt.title('Energy Distribution from Neutron Interactions')
plt.ylabel('Energy (MeV)')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()