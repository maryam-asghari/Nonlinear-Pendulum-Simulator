"""
Energy convergence study for the nonlinear pendulum.

This script demonstrates:

1. Numerical integration of the nonlinear pendulum
2. Computation of the total energy
3. Measurement of energy conservation error
4. Convergence analysis with respect to step size
5. Log-log visualization of energy error

Author: Maryam Asghari
Version: 1.0
Date: June 2026
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt



sys.path.append(
    str(Path(__file__).resolve().parent.parent)
)


from rk4_solver import rk4_solver

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FIGURES_DIR = PROJECT_ROOT / "figures"

FIGURES_DIR.mkdir(exist_ok=True)


def pendulum(t, y):
    """
    Dimensionless nonlinear pendulum.
    
    The governing equation is

    theta'' + sin(theta) = 0

    written as

    theta' = omega
    omega' = -sin(theta)

    Parameters
    ----------
    t : float
        Time.
    y : ndarray
        State vector [theta, omega].

    Returns
    -------
    ndarray
        Time derivatives.
    """
    theta = y[0]
    omega = y[1]

    return np.array([
        omega,
        -np.sin(theta)
    ])


def total_energy(theta, omega):
    r"""
    Compute the dimensionless total energy
    of the nonlinear pendulum.

    Parameters
    ----------
    theta : ndarray
        Pendulum angle.
    omega : ndarray
        Angular velocity.

    Returns
    -------
    ndarray
        Dimensionless total energy of the pendulum
        
            E = \frac{1}{2}\omega^2 + (1 - \cos\theta)
    """

    return 0.5 * omega**2 + (1 - np.cos(theta))

h_values = [
    0.2,
    0.1,
    0.05,
    0.025,
    0.0125
]

energy_errors = []

for h in h_values:

    t, y = rk4_solver(
        pendulum,
        t0=0.0,
        y0=np.array([1.0, 0.0]),
        t_end=20.0,
        h=h
    )

    theta = y[:, 0]
    omega = y[:, 1]

  

    E = total_energy(theta, omega)

    delta_E = np.max(
        np.abs(E - E[0])
    )

    energy_errors.append(delta_E)

    
logh = np.log(h_values)

logE = np.log(energy_errors)
    
slope, intercept = np.polyfit(
    logh,
    logE,
    1
    )

print("Nonlinear Pendulum Energy Convergence Study")
print("-" * 50)
print(f"Measured slope = {slope:.3f}")
print()

print("Step Size    Maximum Energy Error")
print("-" * 35)

# Ideal fourth-order convergence reference
reference = energy_errors[0] * (np.array(h_values) / h_values[0])**4

for h, err in zip(h_values, energy_errors):
    print(f"{h:8.5f}    {err:.6e}") 

plt.figure()

plt.plot(
    logh,
    logE,
    'o-',
    label=f"Slope = {slope:.3f}"
)

plt.plot(
    logh,
    np.log(reference),
    "--",
    label="Fourth-order reference"
)

plt.xlabel(r"$\log(h)$")
plt.ylabel(r"$\log(\Delta E)$")
plt.title("RK4 Energy Convergence Study")
plt.grid(True, alpha=0.3)
plt.legend()

plt.savefig(
    str(FIGURES_DIR / "energy_convergence.png"),
    dpi=300,
    bbox_inches="tight"
)


plt.show()
