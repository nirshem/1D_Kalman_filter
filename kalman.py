import numpy as np
import matplotlib.pyplot as plt

# Simulated noisy measurements
np.random.seed(0)
true_value = 10
measurements = true_value + np.random.normal(0, 2, 1000)

# Initial guesses
x = 0.0      # initial state estimate
P = 1.0      # initial uncertainty

Q = 0.1     # process noise
R = 4.0      # measurement noise (variance)

estimates = []

for z in measurements:
    # ---- Prediction step ----
    P = P + Q

    # ---- Update step ----
    K = P / (P + R)
    x = x + K * (z - x)
    P = (1 - K) * P

    estimates.append(x)

# Plot results
plt.plot(measurements, 'r.', label="Measurements")
plt.plot(estimates, 'b-', label="Kalman Estimate")
plt.axhline(true_value, color='g', linestyle='--', label="True Value")
plt.legend()
plt.title("Simple 1D Kalman Filter")
plt.show()