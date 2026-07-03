import json
import os

def save_json(data, filepath):
    """Save data to a JSON file."""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

def load_json(filepath):
    """Load data from a JSON file."""
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def ensure_list(item):
    """Ensure the item is a list."""
    if isinstance(item, list):
        return item
    if item is None:
        return []
    return [item]
