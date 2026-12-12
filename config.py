"""
config.py
=========
Shared config loader for the photo organizer scripts.
Reads config.yaml from the same directory as the scripts.
"""

import sys
from pathlib import Path

import yaml

CONFIG_PATH = Path(__file__).resolve().parent / "config.yaml"


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        sys.exit(
            "config.yaml not found.\n"
            "Copy config.example.yaml to config.yaml and edit it:\n"
            f"  {CONFIG_PATH.parent / 'config.example.yaml'}"
        )
    try:
        with open(CONFIG_PATH, encoding="utf-8") as f:
            cfg = yaml.safe_load(f) or {}
    except yaml.YAMLError as e:
        sys.exit(f"config.yaml is not valid YAML:\n{e}")
    if not isinstance(cfg, dict):
        sys.exit("config.yaml must contain a YAML mapping (key: value pairs).")
    return cfg
