#!/usr/bin/env python3

import sys
import os
import site

if sys.prefix == sys.base_prefix:
    print("MATRIX STATUS: You're still plugged in")

    print(f"\nCurrent Python: {sys.executable}")
    print(f"Virtual Environment: None detected")

    print("\nWARNING: You're in the global environment!")
    print("The machines can see everything you install.")

    print("\nTo enter the construct, run:")
    print("python -m venv matrix_env")
    print("source matrix_env/bin/activate # On Unix")
    print("matrix_env\\Scripts\\activate # On Windows")

    print("\nThen run this program again.")

else:
    env_path = os.path.abspath(sys.prefix)
    env_name = os.path.basename(env_path)

    print("MATRIX STATUS: Welcome to the construct")

    print(f"\nCurrent Python: {sys.executable}")
    print(f"Virtual Environment: {env_name}")
    print(f"Environment Path: {env_path}")

    print("\nSUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting the global system.")

    print("\nPackage installation path:")
    for path in site.getsitepackages():
        print(path)
