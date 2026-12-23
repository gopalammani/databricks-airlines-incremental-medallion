"""Starter utilities for loading non-secret environment configuration.

TODO: Add validation for approved configuration fields once the deployment
contract is defined. Never load credentials from checked-in configuration.
"""

import json
from pathlib import Path
from typing import Any


def load_environment_config(environment: str) -> dict[str, Any]:
    """Load a checked-in JSON configuration by environment name."""
    if not environment.isidentifier():
        raise ValueError("Environment must be a simple identifier.")

    config_path = Path(__file__).with_name(f"{environment}.json")
    if not config_path.is_file():
        raise FileNotFoundError(f"Configuration does not exist: {config_path}")

    with config_path.open(encoding="utf-8") as config_file:
        config = json.load(config_file)

    if not isinstance(config, dict):
        raise ValueError(f"Configuration must contain a JSON object: {config_path}")
    return config
