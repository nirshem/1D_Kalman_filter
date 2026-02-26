📘 Simple 1D Kalman Filter (Python)

This project demonstrates a basic 1-dimensional Kalman Filter implemented in Python using NumPy and Matplotlib.

It simulates noisy measurements of a constant value and shows how the Kalman Filter progressively improves its estimate over time.

📊 Overview

We simulate:

A true constant value of 10

Noisy measurements generated using Gaussian noise

A Kalman Filter that estimates the true value from noisy observations

The script visualizes:

Red dots → Noisy measurements

Blue line → Kalman filter estimate

Green dashed line → True value

🧠 How It Works

The Kalman Filter operates in two repeating steps:

1️⃣ Prediction Step

Updates the uncertainty:

P = P + Q

Where:

P = estimate uncertainty

Q = process noise (model uncertainty)

2️⃣ Update Step

Computes the Kalman Gain and corrects the estimate:

K = P / (P + R)
x = x + K * (z - x)
P = (1 - K) * P

Where:

K = Kalman Gain

R = measurement noise (variance)

z = current measurement

x = state estimate

📦 Requirements

Install dependencies:

pip install numpy matplotlib

Libraries used:

numpy

matplotlib

▶️ How to Run

Save the script as:

kalman_filter.py

Then run:

python kalman_filter.py

A plot window will open displaying the filter performance.

⚙️ Parameters Used
Parameter	Value	Description
true_value	10	Actual constant value
Q	0.1	Process noise
R	4.0	Measurement noise variance
P	1.0	Initial uncertainty
x	0.0	Initial state estimate
📈 Expected Behavior

Early estimates fluctuate significantly.

Over time, the Kalman estimate converges toward the true value.

The filter smooths out measurement noise effectively.

📚 What This Demonstrates

This example shows:

State estimation

Noise filtering

Recursive Bayesian estimation

The power of the Kalman Gain

It is a minimal, beginner-friendly implementation ideal for learning how Kalman Filters work.

🧩 Possible Extensions

You could extend this project by:

Adding a dynamic system model

Implementing a 2D Kalman Filter

Comparing with a moving average filter

Turning it into a reusable class

Adding real sensor data

🖼 Example Output

The resulting plot clearly shows how the blue Kalman estimate stabilizes around the true value while ignoring measurement noise.

📄 License

Free to use for educational purposes.

If you'd like, I can also generate:

A more technical README (with equations)

A GitHub-optimized version with badges

A version including mathematical derivations

A class-based reusable implementation

A Jupyter Notebook version
