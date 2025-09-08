import numpy as np
import matplotlib.pyplot as plt

# Constants
DT_ENERGY = 17.6  # MeV per D-T fusion reaction
BORON_CAPTURE_ENERGY = 2.3  # MeV per neutron captured by B-10
NEUTRON_ENERGY = 14.1  # MeV carried by neutron
ALPHA_ENERGY = 3.5  # MeV carried by helium nucleus

# Parameters (can be tuned)
fuel_mass_mg = 10  # milligrams of D-T fuel
reactions_per_mg = 3.01e17  # approx. reactions per mg (based on Avogadro's number)
neutron_capture_efficiency = 0.85  # fraction of neutrons captured by boron
reaction_efficiency = 0.65  # fraction of fuel that undergoes fusion

# Calculations
total_reactions = fuel_mass_mg * reactions_per_mg * reaction_efficiency
fusion_energy_total = total_reactions * DT_ENERGY  # MeV
captured_neutrons = total_reactions * neutron_capture_efficiency
boron_energy_total = captured_neutrons * BORON_CAPTURE_ENERGY  # MeV

# Total energy output
total_energy_MeV = fusion_energy_total + boron_energy_total
total_energy_Joules = total_energy_MeV * 1.60218e-13  # Convert MeV to Joules

# Radiation profile
neutron_radiation_MeV = total_reactions * NEUTRON_ENERGY * (1 - neutron_capture_efficiency)
alpha_radiation_MeV = total_reactions * ALPHA_ENERGY + boron_energy_total

# Output
print(f"Total fusion reactions: {total_reactions:.20e}")
print(f"Fusion energy: {fusion_energy_total:.20e} MeV")
print(f"Boron capture energy: {boron_energy_total:.20e} MeV")
print(f"Total energy output: {total_energy_MeV:.20e} MeV ({total_energy_Joules:.20e} J)")
print(f"Residual neutron radiation: {neutron_radiation_MeV:.20e} MeV")
print(f"Alpha particle energy (recoverable): {alpha_radiation_MeV:.20e} MeV")

# Chart 1: Energy Contributions
energy_labels = ['Fusion Energy', 'Boron Capture Energy']
energy_values = [fusion_energy_total, boron_energy_total]

plt.figure(figsize=(8, 5))
plt.bar(energy_labels, energy_values, color=['dodgerblue', 'orange'])
plt.title('Energy Contributions from Fusion and Boron Capture')
plt.ylabel('Energy (MeV)')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()

# Chart 2: Radiation Profile
radiation_labels = ['Residual Neutron Radiation', 'Alpha Particle Energy']
radiation_values = [neutron_radiation_MeV, alpha_radiation_MeV]

plt.figure(figsize=(8, 5))
plt.bar(radiation_labels, radiation_values, color=['crimson', 'mediumseagreen'])
plt.title('Radiation Profile')
plt.ylabel('Energy (MeV)')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()