# Nonlinear Pendulum Simulator

A Python project for simulating the dynamics of a nonlinear pendulum using the classical fourth-order Runge-Kutta (RK4) method.

## Overview

This project investigates the numerical solution of the nonlinear pendulum equation

$$
\frac{d^2\theta}{dt^2} + \sin(\theta)=0
$$

which is transformed into the equivalent first-order system

$$
\frac{d\theta}{dt}=\omega
$$

$$
\frac{d\omega}{dt}=-\sin(\theta).
$$

The numerical integration is performed using the classical fourth-order Runge-Kutta method (RK4).

The project demonstrates:

* Numerical integration of nonlinear ordinary differential equations
* Phase-space analysis
* Energy conservation diagnostics
* Convergence studies
* Scientific visualization using Matplotlib

---

## Project Structure

```text
Nonlinear-Pendulum-Simulator/
│
├── rk4_solver.py
│
├── examples/
│   ├── pendulum_example.py
│   └── energy_convergence.py
│
├── figures/     # generated automatically 
│   ├── pendulum_angle.png
│   ├── pendulum_velocity.png
│   ├── pendulum_phase_space.png
│   ├── pendulum_energy.png
│   ├── pendulum_energy_error.png
│   └── energy_convergence.png  
│
├── README.md
└── .gitignore
```

---

## Mathematical Model

The dimensionless nonlinear pendulum is governed by

$$
\theta''+\sin(\theta)=0.
$$

Unlike the small-angle approximation,

$$
\sin(\theta)\approx\theta,
$$

the full nonlinear equation is solved without approximation.

---

## Numerical Method

The classical RK4 method evaluates four intermediate slopes:

$$
k_1=f(t_n,y_n)
$$

$$
k_2=f\left(t_n+\frac{h}{2},
y_n+\frac{h}{2}k_1\right)
$$

$$
k_3=f\left(t_n+\frac{h}{2},
y_n+\frac{h}{2}k_2\right)
$$

$$
k_4=f(t_n+h,y_n+hk_3)
$$

and updates the solution according to

$$
y_{n+1}=y_n+\frac{h}{6}\left(k_1+2k_2+2k_3+k_4\right).
$$

The RK4 method is fourth-order accurate, with global truncation error


$$
O(h^4).
$$

---

## Examples

### 1. Nonlinear Pendulum Simulation

The file

```text
examples/pendulum_example.py
```

computes:

* Pendulum angle versus time
* Angular velocity versus time
* Phase-space trajectory (θ, ω)
* Energy conservation diagnostics

Generated figures:

* `pendulum_angle.png`
* `pendulum_velocity.png`
* `pendulum_phase_space.png`
* `pendulum_energy.png`
* `pendulum_energy_error.png`


---

### 2. Energy Conservation Study

The file

```text
examples/energy_convergence.py
```

evaluates the conservation of the pendulum energy

$$
E=
\frac{1}{2}\omega^2
+
(1-\cos\theta).
$$

The maximum energy deviation is measured as

$$
\Delta E =
\max_t \left|E(t)-E(0)\right|.
$$

A convergence study is performed for multiple step sizes.

The resulting log-log plot demonstrates the expected high-order accuracy of the RK4 method.

The measured slope is close to 4, consistent with the expected fourth-order convergence of the RK4 method.


Generated figure:

* `energy_convergence.png`

---

## Running the Examples

Run the nonlinear pendulum simulation:

```bash
python examples/pendulum_example.py
```

Run the energy conservation study:

```bash
python examples/energy_convergence.py
```

---

## Requirements

* Python 3.10+
* NumPy
* Matplotlib

Install dependencies:

```bash
pip install numpy matplotlib
```

---

## Author

Maryam Asghari

June 2026
 
