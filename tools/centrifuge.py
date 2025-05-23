import matplotlib.pyplot as plt
import numpy as np

k = 1.380649e-23  # m2 kg s-2 k-1
pi = 3.1415
T = 298  # K

# Solvent: Water
DEN_M = 1000  # kg/m3 
ETA = 0.89e-3  # Pa.s

# Sample details
DEN_S = 1350  # kg/m3
H = 2e-2  # m
# H = 90e-3  # m

# Centrifuge settings
G = 10_000   # rcf
t = 10 * 60  # seconds


def main():
    r = np.geomspace(10e-9, 1000e-9, 201)
    l = [sedimentation_fraction(ri) for ri in r]

    plt.plot(r*1e9, l)
    plt.xscale('log')
    plt.xlabel('size [nm]')
    plt.ylabel('supernatant')
    plt.show()


def sedimentation_fraction(r):
    v_sed = 2/9 * r**2 * (DEN_S - DEN_M) * G / ETA
    D = k*T / (6*pi*ETA*r)
    x = v_sed*t - (2 * D * t)**0.5
    x = max(0, min(x, H))
    return 1 - x / H


if __name__ == "__main__":
    main()