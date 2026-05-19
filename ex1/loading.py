#!/usr/bin/env python3

import sys
import importlib


def check_environment() -> None:
    if sys.prefix == sys.base_prefix:
        print("MATRIX STATUS: You're still plugged in")

        print(f"\nCurrent Python: {sys.executable}")
        print("Virtual Environment: None detected")

        print("\nWARNING: You're in the global environment!")
        print("The machines can see everything you install.")

        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")

        print("\nThen run this program again.")

def check_dependencies() -> dict:
    print("\nChecking dependencies:")

    packages = ["pandas", "numpy", "matplotlib", "requests"]
    available_modules = {}

    descriptions = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "requests": "Network access ready",
        "matplotlib": "Visualization ready"
    }

    for package in packages:
        try:
            module = importlib.import_module(package)
            version = module.__version__

            print(
                f"[OK] {package} ({version}) - "
                f"{descriptions[package]}"
            )

            available_modules[package] = module

        except ImportError:
            print(f"[MISSING] {package}")
            print(f"pip install {package}")

    return available_modules


# u(t) = sin(ωt) + bruit
def generate_matrix_data() -> tuple:
    import numpy as np

    print("\nProcessing 1000 data points...")

    time = np.arange(1000)

    # u(t) = sin(ωt)
    signal = np.sin(time * 2)

    # bruit gaussien η(t)
    noise = np.random.normal(0, 0.1, 1000)

    # u(t) = sin(ωt) + η(t)
    signal = signal + noise

    return time, signal


def create_dataframe(time, signal):
    import pandas as pd

    df = pd.DataFrame({
        "time": time,
        "signal": signal
    })

    return df


def analyze_data(df) -> dict:
    print("\nAnalyzing Matrix data...")

    mean = df["signal"].mean()
    std = df["signal"].std()
    min_val = df["signal"].min()
    max_val = df["signal"].max()

    print(f"Mean: {mean}")
    print(f"Std: {std}")
    print(f"Min: {min_val}")
    print(f"Max: {max_val}")

    return {
        "mean": mean,
        "std": std,
        "min": min_val,
        "max": max_val
    }


def create_visualization(df) -> None:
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
    import matplotlib.pyplot as plt

    mean = df["signal"].mean()
    std = df["signal"].std()
    min_val = df["signal"].min()
    max_val = df["signal"].max()

    categories = ["Mean", "Std", "Min", "Max"]
    values = [mean, std, min_val, max_val]

    plt.figure(figsize=(10, 5))

    plt.bar(categories, values)

    plt.title("Matrix Signal Statistics")
    plt.xlabel("Statistics")
    plt.ylabel("Values")

    plt.savefig("diagramme.png")

    print("Results saved to: diagramme.png")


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
