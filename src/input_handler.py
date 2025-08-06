import sys
import os
import re

# Add project root directory to sys.path at runtime
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import difflib
from src.logger import logger
from src.machine import Machine
from src.service_configurator import configure_nginx
import json
from jsonschema import validate, ValidationError


# JSON Schema Definition
allowed_os = ["Ubuntu", "CentOS", "Windows"]
machine_schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "os": {
            "type": "string",
            "enum": allowed_os
        },
        "cpu": {
            "type": "integer",
            "minimum": 1
        },
        "ram": {
            "type": "integer",
            "minimum": 1
        },
    },
    "required": ["name", "os", "cpu", "ram"],
    "additionalProperties": False
}

# Aliases and common user typos
os_alias_map = {
    "win": "Windows",
    "windows": "Windows",
    "ubuntu": "Ubuntu",
    "ubunto": "Ubuntu",
    "centos": "CentOS",
    "cent os": "CentOS"
}
# Normalizing the name of the OS the user chooses
def normalize_os(user_input):
    input_clean = user_input.strip().lower()

    # Trying alias map first
    if input_clean in os_alias_map:
        return os_alias_map[input_clean]

    # Trying close match (60% match)
    closest = difflib.get_close_matches(input_clean, [x.lower() for x in allowed_os], n=1, cutoff=0.6)
    if closest:
        for real_os in allowed_os:
            if real_os.lower() == closest[0]:
                return real_os

    return None

def prompt_for_int(field_name, min_value=1):
    while True:
        value = input(f"Enter {field_name} (minimum {min_value}): ").strip()
        try:
            int_val = int(value)
            if int_val < min_value:
                raise ValueError
            return int_val
        except ValueError:
            print(f"Invalid {field_name}. Must be a number >= {min_value}.\n")
            logger.error(f"Invalid {field_name} input: {value}")

# Get user input function
def get_user_input():
    machines = []
    print("Enter machine definitions. Type 'done' to finish.\n")

    while True:
        name = input("Enter machine name (or 'done'): ").strip()

        if name.lower() == "done":
            break
        if not name:
            print("Machine name cannot be empty.\n")
            logger.error("Empty machine name input.")
            continue
        if " " in name:
            print("Machine name cannot contain spaces. Use hyphens or underscores instead.\n")
            logger.error(f"Invalid machine name with spaces: {name}")
            continue
        if not re.match(r"^[a-zA-Z][a-zA-Z0-9_-]*$", name):
            print("Invalid machine name. Use only letters, numbers, hyphens, and underscores. Name must not start with a number\n")
            logger.error(f"Invalid machine name format: {name}")
            continue

        while True:
            os_input = input("Enter OS type (Ubuntu/CentOS/Windows): ").strip()
            normalized_os = normalize_os(os_input)

            if normalized_os:
                break
            else:
                msg = f"Unrecognized OS: '{os_input}'. Try one of: {', '.join(allowed_os)}"
                print(msg + "\n")
                logger.error(msg)

        cpu = prompt_for_int("CPU cores", min_value=1)
        ram = prompt_for_int("RAM in GB", min_value=1)

        machine = Machine(name, normalized_os, cpu, ram)

        print("\nReviewing machine:")
        print(f"  Name: {name}")
        print(f"  OS: {normalized_os}")
        print(f"  CPU: {cpu}")
        print(f"  RAM: {ram} GB\n")

        try:
            validate(instance=machine.to_dict(), schema=machine_schema)
            machines.append(machine.to_dict())
            msg = f"Machine added: {machine}"
            print(msg + "\n")
            logger.info(msg)

        except ValidationError as e:
            msg = f"Validation error: {e.message}"
            print(msg + "\n")
            logger.error(msg)

    return machines


# Save to JSON file
def save_to_json(data, path="configs/instances.json"):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    try:
        with open(path, "w") as f:
            json.dump(data, f, indent=4)
        msg = f"Saved {len(data)} machine(s) to {path}"
        print(f"{msg}\n")
        logger.info(msg)
    except Exception as e:
        msg = f"Failed to save machines to {path}: {e}"
        print(f"{msg}\n")
        logger.error(msg)
    
# Main
if __name__ == "__main__":
    instances = get_user_input()
    if instances:
        save_to_json(instances)
        configure_nginx()

    else:
        msg = "No machines were added."
        print(f"{msg}\n")
        logger.info(msg)
