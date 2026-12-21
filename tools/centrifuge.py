"""Plot how much of a sample stays in the supernatant after centrifugation.

A sphere sediments at its Stokes velocity, while diffusion counteracts pelleting.

Usage: pip install matplotlib numpy && python tools/centrifuge.py
"""

from math import pi

import matplotlib.pyplot as plt
import numpy as np

BOLTZMANN = 1.380649e-23  # J/K
STANDARD_GRAVITY = 9.80665  # m/s²

TEMPERATURE = 298  # K
SOLVENT_DENSITY = 1000  # kg/m³, water
SOLVENT_VISCOSITY = 0.89e-3  # Pa·s, water
PARTICLE_DENSITY = 1350  # kg/m³, protein
LIQUID_HEIGHT = 2e-2  # m

RELATIVE_CENTRIFUGAL_FORCE = 10_000  # × g
DURATION = 10 * 60  # s


def supernatant_fraction(radius: np.ndarray) -> np.ndarray:
    """Fraction of particles with the given radii (m) that is still in solution."""
    acceleration = RELATIVE_CENTRIFUGAL_FORCE * STANDARD_GRAVITY
    density_difference = PARTICLE_DENSITY - SOLVENT_DENSITY
    velocity = 2 / 9 * radius**2 * density_difference * acceleration / SOLVENT_VISCOSITY
    diffusion = BOLTZMANN * TEMPERATURE / (6 * pi * SOLVENT_VISCOSITY * radius)
    distance = velocity * DURATION - np.sqrt(2 * diffusion * DURATION)
    return 1 - np.clip(distance / LIQUID_HEIGHT, 0, 1)


def main() -> None:
    radius = np.geomspace(10e-9, 1000e-9, 201)
    plt.semilogx(radius * 1e9, supernatant_fraction(radius))
    plt.xlabel("Particle radius (nm)")
    plt.ylabel("Fraction in supernatant")
    plt.show()


if __name__ == "__main__":
    main()
