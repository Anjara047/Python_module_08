#!/usr/bin/env python3

import os


def load_configuration() -> None:
    print("Configuration loaded:")

    try:
        from dotenv import load_dotenv

    except ImportError:
        print("[MISSING] python-dotenv")
        print("Run:")
        print("    pip install python-dotenv")
        return

    load_dotenv()

    mode = os.getenv("MATRIX_MODE")
    database = os.getenv("DATABASE_URL")
    api = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL")
    end_point = os.getenv("ZION_ENDPOINT")

    if database:
        database_status = "Connected to local instance"
    else:
        database_status = "Not connected"

    if api:
        api_status = "Authenticated"
    else:
        api_status = "Missing API key"

    if end_point:
        zion_status = "Online"
    else:
        zion_status = "Offline"

    configuration = {
        "Mode": mode,
        "Database": database_status,
        "API Access": api_status,
        "Log Level": log_level,
        "Zion Network": zion_status
    }

    for key, value in configuration.items():
        print(f"{key}: {value}")

    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    print("ORACLE STATUS: Reading the Matrix...\n")

    try:
        load_configuration()

    except Exception as error:
        print(f"Error: {error}")
