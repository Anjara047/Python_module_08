#!/usr/bin/env python3
"""
Matrix Signal Analysis
Generates and analyzes a noisy sinusoidal signal, then saves visualizations.
"""

import sys
import importlib


def check_environment() -> None:
    """Print the current Python environment status."""
    if sys.prefix == sys.base_prefix:
        print("MATRIX STATUS: You're still plugged in")
        print(f"\nCurrent Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")
        print("\nTo enter the construct, run:")
        print("  python -m venv matrix_env")
        print("  source matrix_env/bin/activate  # On Unix")
        print("  matrix_env\\Scripts\\activate     # On Windows")
        print("\nThen run this program again.")

def check_dependencies() -> dict:
    """Try to import required packages and report their status."""
    print("\nChecking dependencies:")

    packages = ["pandas", "numpy", "matplotlib", "requests"]
    available_modules = {}

    descriptions = {
        "pandas":     "Data manipulation ready",
        "numpy":      "Numerical computation ready",
        "requests":   "Network access ready",
        "matplotlib": "Visualization ready",
    }

    for package in packages:
        try:
            module = importlib.import_module(package)
            print(f"[OK]      {package} ({module.__version__}) - {descriptions[package]}")
            available_modules[package] = module
        except ImportError:
            print(f"[MISSING] {package}")
            print(f"          pip install {package}")

    return available_modules


def generate_matrix_data() -> tuple:
    """
    Generate a noisy sinusoidal signal: u(t) = sin(ωt) + η(t)
    where η(t) is Gaussian noise with σ = 0.1.
    """
    import numpy as np

    print("\nProcessing 1000 data points...")

    time = np.arange(1000)
    signal = np.sin(time * 0.01)           # u(t) = sin(ωt)
#    noise = np.random.normal(0, 0.2, 1000) # Gaussian noise η(t)
#    signal = signal + noise                # u(t) = sin(ωt) + η(t)

    return time, signal


def create_dataframe(time, signal):
    """Wrap time and signal arrays into a pandas DataFrame."""
    import pandas as pd
    return pd.DataFrame({"time": time, "signal": signal})


def analyze_data(df) -> dict:
    """Compute and print descriptive statistics for the signal."""
    print("\nAnalyzing Matrix data...")

    mean    = df["signal"].mean()
    std     = df["signal"].std()
    min_val = df["signal"].min()
    max_val = df["signal"].max()

    print(f"Mean: {mean}")
    print(f"Std:  {std}")
    print(f"Min:  {min_val}")
    print(f"Max:  {max_val}")

    return {"mean": mean, "std": std, "min": min_val, "max": max_val}


def create_visualization(df) -> None:
    """Plot the signal over time and save to matrix_analysis.png."""
    import matplotlib.pyplot as plt

    print("\nGenerating visualization...")

    plt.figure(figsize=(10, 5))
    plt.plot(df["time"], df["signal"])
    plt.title("Matrix Signal Analysis")
    plt.xlabel("Time")
    plt.ylabel("Signal")
    plt.grid(True)
    plt.savefig("matrix_analysis.png")

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def create_visualization_diagram(df) -> None:
    """Plot a bar chart of signal statistics and save to diagramme.png."""
    import matplotlib.pyplot as plt

    categories = ["Mean", "Std", "Min", "Max"]
    values = [
        df["signal"].mean(),
        df["signal"].std(),
        df["signal"].min(),
        df["signal"].max(),
    ]

    plt.figure(figsize=(8, 3))
    plt.bar(categories, values)
    plt.title("Matrix Signal Statistics")
    plt.xlabel("Statistics")
    plt.ylabel("Values")
    plt.savefig("diagramme.png")

    print("Results saved to: diagramme.png")

def create_visualization_circle(df) -> None:
    import matplotlib.pyplot as plt

    categories = ["Mean", "Std", "Min", "Max"]

    values = [
        abs(df["signal"].mean()),
        abs(df["signal"].std()),
        abs(df["signal"].min()),
        abs(df["signal"].max()),
    ]

    plt.figure(figsize=(8, 8))

    plt.pie(
        values,
        labels=categories,
        autopct="%1.1f%%"
    )

    plt.title("Matrix Signal Statistics")

    plt.savefig("diagramme_circle.png")

    print("Results saved to: diagramme_circle.png")


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...")

    check_environment()

    modules = check_dependencies()

    required = ["numpy", "pandas", "matplotlib"]
    for package in required:
        if package not in modules:
            sys.exit(1)

    time, signal = generate_matrix_data()
    df = create_dataframe(time, signal)

    analyze_data(df)
    create_visualization(df)
    create_visualization_diagram(df)
    create_visualization_circle(df)
